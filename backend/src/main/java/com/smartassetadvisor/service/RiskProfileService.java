package com.smartassetadvisor.service;

import com.smartassetadvisor.util.OccupationRiskMapper;
import org.springframework.stereotype.Service;

@Service
public class RiskProfileService {

    public String calculateRisk(int age, String occupation, double annualIncome, double investmentGoalAmount) {
        int riskScore = 0;

        if (age < 30) {
            riskScore += 2;
        } else if (age < 50) {
            riskScore += 1;
        }

        riskScore += OccupationRiskMapper.getRiskScore(occupation);

        if (annualIncome < 100000) {
            riskScore += 0;
        } else if (annualIncome <= 500000) {
            riskScore += 1;
        } else if (annualIncome <= 1000000) {
            riskScore += 2;
        } else {
            riskScore += 3;
        }

        if (investmentGoalAmount < 500000) {
            riskScore += 1;
        } else if (investmentGoalAmount <= 2000000) {
            riskScore += 0;
        } else {
            riskScore -= 1;
        }

        double goalToIncomeRatio = investmentGoalAmount / annualIncome;
        if (goalToIncomeRatio > 2.0) {
            riskScore -= 1;  
        } else if (goalToIncomeRatio < 0.5) {
            riskScore += 1;  
        }

        if (riskScore >= 5) {
            return "High";
        } else if (riskScore >= 3) {
            return "Medium";
        } else {
            return "Low";
        }
    }
}
