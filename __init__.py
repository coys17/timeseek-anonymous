"""
TimeSeek: Temporal Reliability of Agentic Forecasters

A benchmark for evaluating when agentic LLM forecasters (autonomous systems that search the web and reason over evidence) are reliable enough to trust over prediction markets.
"""

from config import AgenticAPIConfig, AGENTIC_MODEL_ROUTES

__version__ = "0.1.0"
__all__ = ["AgenticAPIConfig", "AGENTIC_MODEL_ROUTES"]
