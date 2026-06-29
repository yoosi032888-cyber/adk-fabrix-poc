package com.example.aib.service;

import com.example.aib.dto.ChatRequest;
import com.example.aib.dto.ChatResponse;
import com.example.aib.dto.OrganizationConfig;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.reactive.function.client.WebClient;

import java.util.LinkedHashMap;
import java.util.Map;

@Service
public class AgentClientService {
    private final WebClient webClient;
    private final String agentChatPath;

    public AgentClientService(WebClient agentWebClient,
                              @Value("${agent.chat-path:/agent/chat}") String agentChatPath) {
        this.webClient = agentWebClient;
        this.agentChatPath = agentChatPath;
    }

    public ChatResponse chat(ChatRequest request, OrganizationConfig organizationConfig) {
        AgentChatRequest agentRequest = new AgentChatRequest(
                request.contents(),
                request.extraParams(),
                organizationConfig
        );

        try {
            return webClient.post()
                    .uri(agentChatPath)
                    .bodyValue(agentRequest)
                    .retrieve()
                    .bodyToMono(ChatResponse.class)
                    .block();
        } catch (RuntimeException e) {
            Map<String, Object> debug = new LinkedHashMap<>();
            debug.put("rootAgentId", organizationConfig.rootAgentId());
            debug.put("tenantId", request.extraParams() == null ? null : request.extraParams().tenantId());
            debug.put("error", "AGENT_SERVER_CALL_FAILED");
            debug.put("message", e.getMessage());
            return new ChatResponse("Python Agent 서버 호출에 실패했습니다.", debug);
        }
    }

    private record AgentChatRequest(
            java.util.List<String> contents,
            com.example.aib.dto.ExtraParams extraParams,
            OrganizationConfig organizationConfig
    ) {
    }
}
