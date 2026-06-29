package com.example.aib.dto;

import java.util.List;

public record ChatRequest(
        List<String> contents,
        ExtraParams extraParams
) {
}
