# Aarush Pathuri 10-02-2025
# Lab Week 4 - Module containing finance-related calculation functions
# This module contains functions for calculating APR and compound amount

def annualPercentageRate(periodic_rate_percent, periods_per_year):
    return periodic_rate_percent * periods_per_year


def compoundAmount(periodic_rate_percent, periods_per_year, principal, years):
    r = periodic_rate_percent / 100
    n = periods_per_year * years
    return round(principal * ((1 + r) ** n), 2)
