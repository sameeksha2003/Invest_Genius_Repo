package com.smartassetadvisor.util;

import java.util.HashMap;
import java.util.Map;

public class OccupationRiskMapper {

    private static final Map<String, Integer> occupationRiskMap = new HashMap<>();

    static {
        occupationRiskMap.put("student", 2);
        occupationRiskMap.put("entrepreneur", 2);
        occupationRiskMap.put("startup founder", 2);
        occupationRiskMap.put("freelancer", 2);
        occupationRiskMap.put("artist", 2);
        occupationRiskMap.put("business", 2);
        occupationRiskMap.put("engineer", 1);
        occupationRiskMap.put("doctor", 1);
        occupationRiskMap.put("software developer", 1);
        occupationRiskMap.put("data scientist", 1);
        occupationRiskMap.put("teacher", 1);
        occupationRiskMap.put("manager", 1);
        occupationRiskMap.put("analyst", 1);
        occupationRiskMap.put("private sector", 1);
        occupationRiskMap.put("government employee", 1);
        occupationRiskMap.put("consultant", 1);
        occupationRiskMap.put("retired", 0);
        occupationRiskMap.put("unemployed", 0);
        occupationRiskMap.put("homemaker", 0);
        occupationRiskMap.put("part-time", 0);
        occupationRiskMap.put("volunteer", 0);
    }

    public static int getRiskScore(String occupation) {
        return occupationRiskMap.getOrDefault(occupation.toLowerCase(), 1); 
    }
}
