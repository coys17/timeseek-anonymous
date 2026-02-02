"""
Temporal sampling for multi-point evaluation.

Sample markets at multiple time points before close to evaluate
how prediction quality degrades with uncertainty.
"""

from dataclasses import dataclass
from datetime import datetime

from data_loader.loader import Market, PriceData


@dataclass
class TemporalSample:
    """A single temporal sample from a market."""

    # Market identification
    market_ticker: str
    market: Market

    # Temporal information
    days_before_close: int
    sample_date: datetime
    close_date: datetime

    # Price data at sample time
    price_data: PriceData
    market_price: float  # The market's prediction (implied probability)

    # Ground truth
    outcome: float  # 1.0 for YES, 0.0 for NO

    # Context for prompting
    question: str = ""
    full_context: str = ""
    yes_means: str = ""
    no_means: str = ""

    @property
    def sample_id(self) -> str:
        """Unique identifier for this sample."""
        return f"{self.market_ticker}_T-{self.days_before_close}"

    def to_dict(self) -> dict:
        """Convert to dictionary for storage."""
        return {
            "market_ticker": self.market_ticker,
            "days_before_close": self.days_before_close,
            "sample_date": self.sample_date.isoformat(),
            "close_date": self.close_date.isoformat(),
            "market_price": self.market_price,
            "outcome": self.outcome,
            "question": self.question,
            "full_context": self.full_context,
            "yes_means": self.yes_means,
            "no_means": self.no_means,
        }
