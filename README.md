# Secure Network Log Analyzer with AI Insights

This project is a lightweight log analysis system designed to process raw network logs and convert them into actionable insights for troubleshooting.

The system combines deterministic log parsing and rule-based detection with a local LLM (phi3 via Ollama) to generate human-readable analysis, including root cause, severity, and suggested fixes.

## Key Features

- Log parsing and normalization
- Sensitive data sanitization (e.g., IP masking)
- Rule-based anomaly detection (errors, high CPU, etc.)
- AI-driven summarization using local LLM (phi3)
- Modular pipeline for easy extension

## Architecture

Log Input → Parser → Sanitizer → Detector → LLM → Output

## Tech Stack

- Python
- Ollama (local LLM runtime)
- Phi-3 model
- Regex-based parsing
- REST API (for LLM interaction)

## Use Case

Designed for network engineers to:
- Quickly identify issues from logs
- Understand root causes without manual inspection
- Improve troubleshooting efficiency

## Status

This is a small-scale prototype focused on understanding core concepts:
- Structured log processing
- AI-assisted analysis
- Secure data handling

Future improvements may include:
- Log clustering and anomaly detection
- Real-time log streaming
- Dashboard visualization
