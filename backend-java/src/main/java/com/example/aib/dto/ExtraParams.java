package com.example.aib.dto;

import java.util.List;

public record ExtraParams(
        String userId,
        String tenantId,
        String email,
        String deptCode,
        List<String> roles,
        String worksUserId
) {
}
