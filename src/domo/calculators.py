from datetime import datetime, timedelta

from .logging import DomoLog, LogLevels


class Calculator:
    """Base class for all calculator classes"""

    def update(self, new_value: float | None) -> float:
        """
        Update the calculation and return the updated value.
        """
        raise NotImplementedError("Subclasses must implement the update method.")


class TimedSampleList(Calculator):
    """
    A class to store samples with timestamps and provide methods to update and retrieve values based on a sliding window of time.
    The samples are stored as a list of tuples, where each tuple contains a timestamp and a corresponding value.
    On update, the class appends a new sample and removes any samples that are older than 5 minutes.
    """

    def __init__(self) -> None:
        self.samples: list[tuple[datetime, float]] = []
        self.max_time: timedelta = timedelta(minutes=5)

    def update(self, new_value: float | None) -> float:
        """
        Update the sample list with a new value and remove any samples that are older than the maximum time window.
        """
        DomoLog(level=LogLevels.DEBUG, message=f" Entered {self.__class__.__name__}.update()")
        if new_value:
            DomoLog(level=LogLevels.DEBUG, message=f"  New value to append [{new_value}]")
            now: datetime = datetime.now()
            self.samples.append((now, new_value))
        else:
            DomoLog(level=LogLevels.DEBUG, message="  No New value to append")

        self.prune()
        result: float = self.calculate()
        DomoLog(level=LogLevels.DEBUG, message=f" Leaving {self.__class__.__name__}.update() with result [{result}]")
        return result

    def calculate(self) -> float:
        """
        Abstract method to do the actual calculation.
        This method should be implemented by subclasses to provide specific calculations (e.g., average, maximum)
        """
        raise NotImplementedError("Subclasses must implement the calculation method.")

    def prune(self) -> None:
        """
        Prune the sample list by removing any samples that are older than the maximum time window.
        """
        DomoLog(level=LogLevels.DEBUG, message=f" Entered {self.__class__.__name__}.prune()")
        if self.samples:
            now: datetime = datetime.now()
            DomoLog(level=LogLevels.DEBUG, message=f"  Sample count before pruning [{len(self.samples)}]")
            self.samples = [(timestamp, value) for timestamp, value in self.samples if now - timestamp <= self.max_time]
            DomoLog(level=LogLevels.DEBUG, message=f"  Sample count after pruning [{len(self.samples)}]")
        else:
            DomoLog(level=LogLevels.DEBUG, message="  Zero samples")

        DomoLog(level=LogLevels.DEBUG, message=f" Leaving {self.__class__.__name__}.prune()")


class Average(TimedSampleList):
    """
    A class to calculate the average value based on a sliding window of samples.
    Inherits from TimedSampleList and implements the calculate method to return the average of the stored samples.
    """

    def __init__(self) -> None:
        super().__init__()

    def calculate(self) -> float:
        """
        Calculate the average of the stored samples.

        Returns
        -------
            float: The average value of the samples, or 0 if there are no samples.
        """
        DomoLog(level=LogLevels.DEBUG, message=f" Entered {self.__class__.__name__}.calculate()")

        result: float = 0
        if self.samples:
            DomoLog(level=LogLevels.DEBUG, message="  Calculating")
            sum_value: float = sum(value for _, value in self.samples)
            result = sum_value / len(self.samples)
        else:
            DomoLog(level=LogLevels.DEBUG, message="  Nothing to calculate")

        DomoLog(level=LogLevels.DEBUG, message=f" Leaving {self.__class__.__name__}.calculate() with result [{result}]")
        return result


class Maximum(TimedSampleList):
    """
    A class to calculate the maximum value based on a sliding window of samples.
    Inherits from TimedSampleList and implements the calculate method to return the maximum of the stored samples.
    """

    def __init__(self) -> None:
        super().__init__()

    def calculate(self) -> float:
        """
        Calculate the maximum of the stored samples.

        Returns
        -------
            float: The maximum value of the samples, or 0 if there are no samples.
        """
        DomoLog(level=LogLevels.DEBUG, message=f" Entered {self.__class__.__name__}.calculate()")

        result: float = 0
        if self.samples:
            DomoLog(level=LogLevels.DEBUG, message="  Calculating")
            result = max(value for _, value in self.samples)
        else:
            DomoLog(level=LogLevels.DEBUG, message="  Nothing to calculate")

        DomoLog(level=LogLevels.DEBUG, message=f" Leaving {self.__class__.__name__}.calculate() with result [{result}]")
        return result


class AboveZero(Calculator):
    """
    Meters can measure power, which can show a positive or negative value depending on the direction of the power.
    In certain scenarios, we want to show a graph for one direction.
    This class only returns all values above zero.
    """

    def update(self, new_value: float | None) -> float:
        """We are only interested in values above 0 (zero)"""
        DomoLog(level=LogLevels.DEBUG, message=f" Entered {self.__class__.__name__}.update()")

        result: float = 0

        if new_value and new_value > 0:
            result = new_value

        DomoLog(level=LogLevels.DEBUG, message=f" Leaving {self.__class__.__name__}.update() with result [{result}]")
        return result


class BelowZero(Calculator):
    """
    Meters can measure power, which can show a positive or negative value depending on the direction of the power.
    In certain scenarios, we want to show a graph for one direction.
    This class only returns all values below zero, however, it will invert the returned value.
    Therefore, a value of 1 will result in 0, and a value of -1 will result in 1.
    """

    def update(self, new_value: float | None) -> float:
        """We are only interested in values below 0 (zero), but we want to make sure that we return a positive value"""
        DomoLog(level=LogLevels.DEBUG, message=f" Entered {self.__class__.__name__}.update()")

        result: float = 0

        if new_value and new_value < 0:
            result = -new_value

        DomoLog(level=LogLevels.DEBUG, message=f" Leaving {self.__class__.__name__}.update() with result [{result}]")
        return result
