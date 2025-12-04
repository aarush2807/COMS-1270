# Aarush Pathuri 10-02-2025
# Lab Week 4 - Module containing Ohm's Law calculation functions
# This module contains functions for calculating voltage, resistance, and current

def calculateVoltage(current, resistance):
    return current * resistance


def calculateResistance(current, voltage):
    return voltage / current


def calculateCurrent(resistance, voltage):
    return voltage / resistance
