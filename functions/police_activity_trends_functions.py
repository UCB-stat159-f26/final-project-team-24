import pandas as pd
import matplotlib.pyplot as plt

def percent_by(data, period):
    """
    Find what percent of rows happen in each hour of the day, weekday, or month.
    
    Parameters:
        data: DataFrame with a "DateTime" column
        period: a string that's either "hour", "weekday", or "month"

    Returns:
        Series of percents that add up to 100. 
        If by hour, indexed by hour (0 is midnight, 23 is 11 PM)
        If by weekday, indexed by weekday (0 is Monday, 6 is Sunday)
        If by month, indexed by month
    """
    if period == "hour":
        groups = data["DateTime"].dt.hour
    elif period == "weekday":
        groups = data["DateTime"].dt.day_of_week
    elif period == "month":
        groups = data["DateTime"].dt.to_period("M")
    else:
        raise ValueError('period must be "hour", "weekday" or "month"')
    counts = groups.value_counts().sort_index()
    return counts / counts.sum() * 100


def plot_activity_ts(stops, crimes, calls, title, xlabel, ylabel):
    """
    Plot stops, crimes and calls as 3 lines on one chart. Used for questions on activity timing.

    Parameters:
        stops, crimes, calls (pandas Series): Data to plot
        title, xlabel, ylabel (string): text for the chart title and axis labels

    Returns:
        matplotlib Axes: The plotted chart
    """
    plt.figure()
    stops.plot(label="Stops")
    crimes.plot(label="Crimes")
    calls.plot(label="Calls")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    return plt.gca()