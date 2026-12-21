import logging

logger = logging.getLogger("shop.reports")


class ReportError(Exception):
    pass


class AggregationError(Exception):
    pass


class MetricError(Exception):
    pass


class StoreError(Exception):
    pass


def _conversion(purchases: int, sessions: int) -> float:
    return purchases / sessions


def _metric(name: str, day: dict) -> float:
    try:
        return _conversion(day["purchases"], day["sessions"])
    except ArithmeticError as exc:
        raise MetricError(f"metric {name} failed") from exc


def _aggregate(days: list[dict]) -> list[float]:
    out = []
    for i, day in enumerate(days):
        for j in range(60):
            logger.info("aggregate day=%s step=%s cache=hit shard=%s", i, j, j % 4)
        try:
            out.append(_metric("conversion", day))
        except MetricError as exc:
            raise AggregationError(f"day {i} aggregation failed") from exc
    return out


def _load_and_aggregate(days: list[dict]) -> list[float]:
    try:
        return _aggregate(days)
    except AggregationError as exc:
        raise StoreError("store aggregation failed") from exc


def daily_report(days: list[dict]) -> dict:
    try:
        values = _load_and_aggregate(days)
    except StoreError as exc:
        raise ReportError("daily report failed") from exc
    return {"days": len(values), "avg_conversion": sum(values) / len(values)}
