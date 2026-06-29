package com.example.aib.dto;

import com.fasterxml.jackson.annotation.JsonAlias;
import com.fasterxml.jackson.annotation.JsonProperty;

public record OrganizationConfig(
        String name,
        @JsonAlias("root_agent_id")
        String rootAgentId,
        WorksConfig works
) {
    public record WorksConfig(
            @JsonAlias("base_url")
            String baseUrl,
            @JsonAlias("system_id")
            String systemId,
            String domain,
            String timezone,
            @JsonAlias("mail_enabled")
            Boolean mailEnabled,
            @JsonAlias("schedule_enabled")
            Boolean scheduleEnabled
    ) {
    }
}
