import yfinance as yf
from typing import Any, Dict, Optional
from datetime import datetime, timedelta


def _to_dict(obj: Any) -> Any:
    """Convert pandas DataFrame/Series to plain dict when possible."""
    try:
        # DataFrame/Series
        return obj.to_dict()
    except Exception:
        try:
            return dict(obj)
        except Exception:
            return obj


class CalendarWrapper:
    """Lightweight wrapper around yfinance.Calendars exposing calendar data
    as plain functions returning JSON-serializable structures where possible.
    
    Supports:
    - Earnings Calendar
    - IPO Calendar
    - Splits Calendar
    - Economic Events Calendar
    """

    def __init__(self, start: Optional[datetime] = None, end: Optional[datetime] = None, session: Optional[Any] = None):
        """
        Initialize CalendarWrapper with optional date range.
        
        Args:
            start: Start date (default: today)
            end: End date (default: today + 7 days)
            session: Optional yfinance session object
        """
        try:
            self.calendar = yf.Calendars(start=start, end=end, session=session)
            self.start = start or datetime.now()
            self.end = end or (datetime.now() + timedelta(days=7))
        except Exception as e:
            raise ValueError(f"Error initializing Calendars: {e}")

    def earnings_calendar(self, **kwargs) -> Any:
        """
        Get earnings calendar.
        
        Optional filters:
        - market_cap: Minimum market cap (e.g., 100_000_000)
        - filter_most_active: Only show actively traded stocks
        - limit: Maximum number of results
        """
        try:
            earnings = self.calendar.get_earnings_calendar(**kwargs)
            return _to_dict(earnings)
        except Exception as e:
            raise ValueError(f"Error getting earnings calendar: {e}")

    def ipo_calendar(self, **kwargs) -> Any:
        """Get IPO calendar."""
        try:
            ipo = self.calendar.get_ipo_info_calendar(**kwargs)
            return _to_dict(ipo)
        except Exception as e:
            raise ValueError(f"Error getting IPO calendar: {e}")

    def splits_calendar(self, **kwargs) -> Any:
        """Get stock splits calendar."""
        try:
            splits = self.calendar.get_splits_calendar(**kwargs)
            return _to_dict(splits)
        except Exception as e:
            raise ValueError(f"Error getting splits calendar: {e}")

    def economic_events_calendar(self, **kwargs) -> Any:
        """Get economic events calendar."""
        try:
            events = self.calendar.get_economic_events_calendar(**kwargs)
            return _to_dict(events)
        except Exception as e:
            raise ValueError(f"Error getting economic events calendar: {e}")

    def all_calendars(self) -> Dict[str, Any]:
        """Get all available calendars in one dict."""
        try:
            return {
                'earnings': self.earnings_calendar(),
                'ipo': self.ipo_calendar(),
                'splits': self.splits_calendar(),
                'economic_events': self.economic_events_calendar()
            }
        except Exception as e:
            raise ValueError(f"Error getting all calendars: {e}")

    # Property-style access shortcuts
    def get_earnings(self) -> Any:
        """Shorthand for earnings_calendar()."""
        return self.earnings_calendar()

    def get_ipo(self) -> Any:
        """Shorthand for ipo_calendar()."""
        return self.ipo_calendar()

    def get_splits(self) -> Any:
        """Shorthand for splits_calendar()."""
        return self.splits_calendar()

    def get_economic_events(self) -> Any:
        """Shorthand for economic_events_calendar()."""
        return self.economic_events_calendar()

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method on the underlying Calendars object.
        
        Args:
            name: Method name
            *args, **kwargs: Arguments to pass
        
        Returns:
            Result converted to dict if possible
        """
        if not hasattr(self.calendar, name):
            raise AttributeError(f"Calendars object has no method/attribute '{name}'")
        
        attr = getattr(self.calendar, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)

    def get_date_range(self) -> Dict[str, datetime]:
        """Return the date range of this calendar."""
        return {
            'start': self.start,
            'end': self.end
        }
