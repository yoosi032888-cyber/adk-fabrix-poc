package com.example.aib.service;

import com.example.aib.dto.ChatRequest;
import com.example.aib.dto.ChatResponse;
import com.example.aib.dto.ExtraParams;
import com.example.aib.dto.OrganizationConfig;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.util.LinkedHashMap;
import java.util.Map;

@Service
public class ChatService {
    private final OrganizationConfigService organizationConfigService;
    private final AgentClientService agentClientService;

    public ChatService(OrganizationConfigService organizationConfigService, AgentClientService agentClientService) {
        this.organizationConfigService = organizationConfigService;
        this.agentClientService = agentClientService;
    }

    public ChatResponse chat(ChatRequest request) {
        ExtraParams extraParams = request.extraParams();
        String tenantId = extraParams == null ? null : extraParams.tenantId();

        if (!StringUtils.hasText(tenantId)) {
            return error("extraParams.tenantId is required", tenantId);
        }

        OrganizationConfig organizationConfig = organizationConfigService.findByTenantId(tenantId);
        if (organizationConfig == null) {
            return error("기관 설정을 찾을 수 없습니다: tenantId=" + tenantId, tenantId);
        }

        return agentClientService.chat(request, organizationConfig);
    }

    private ChatResponse error(String message, String tenantId) {
        Map<String, Object> debug = new LinkedHashMap<>();
        debug.put("tenantId", tenantId);
        debug.put("error", "ORGANIZATION_CONFIG_NOT_FOUND");
        return new ChatResponse(message, debug);
    }
}
