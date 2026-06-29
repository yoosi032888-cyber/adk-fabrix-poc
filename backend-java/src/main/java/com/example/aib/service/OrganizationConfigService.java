package com.example.aib.service;

import com.example.aib.dto.OrganizationConfig;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.dataformat.yaml.YAMLMapper;
import org.springframework.core.io.ClassPathResource;
import org.springframework.stereotype.Service;

import java.io.IOException;
import java.io.InputStream;
import java.util.Map;

@Service
public class OrganizationConfigService {
    private final Map<String, OrganizationConfig> organizations;

    public OrganizationConfigService() {
        this.organizations = loadOrganizations();
    }

    public OrganizationConfig findByTenantId(String tenantId) {
        return organizations.get(tenantId);
    }

    private Map<String, OrganizationConfig> loadOrganizations() {
        ClassPathResource resource = new ClassPathResource("config/organizations.yaml");
        YAMLMapper mapper = new YAMLMapper();
        try (InputStream inputStream = resource.getInputStream()) {
            OrganizationConfigFile configFile = mapper.readValue(inputStream, OrganizationConfigFile.class);
            return configFile.organizations();
        } catch (IOException e) {
            throw new IllegalStateException("Failed to load config/organizations.yaml", e);
        }
    }

    private record OrganizationConfigFile(
            @JsonProperty("organizations") Map<String, OrganizationConfig> organizations
    ) {
    }
}
