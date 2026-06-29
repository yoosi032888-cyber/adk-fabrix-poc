package com.example.aib.dto;

import java.util.Map;

public record ChatResponse(
        String answer,
        Map<String, Object> debug
) {
}
