import pandas as pd
import matplotlib.pyplot as plt

# Normalize the data to see trends. Divide data by its mean to get % of avg graph
def percent_by_hour(data):
    """
    Find what percent of rows happen in each hour of the day.
    
    Parameters:
        data: DataFrame with a "DateTime" column

    Returns:
        Series of percents, indexed by hour (0 is midnight, 23 is 11 PM)
    """
    return data["DateTime"].dt.hour.value_counts(normalize=True).sort_index() * 100

def percent_by_weekday(data):
    """
    Find what percent of rows happen on each day of the week.

    Parameters:
        data: DataFrame with a "DateTime" column

    Returns:
        Series of percents, indexed by weekday (0 is Monday, 6 is Sunday)
    """
    return data["DateTime"].dt.day_of_week.value_counts(normalize=True).sort_index() * 100

def percent_of_average_month(data):
    """
    Count rows per month and show each month as a percent of the average month.

    Parameters:
        data: DataFrame with a "DateTime" column

    Returns:
        Series of percents, indexed by month (100 means an average month)
    """
    per_month = data.groupby(data["DateTime"].dt.to_period("M")).size()
    return per_month / per_month.mean() * 100

def plot_activity_ts(stops, crimes, calls, title, xlabel, ylabel):
    """
    Plot stops, crimes and calls as 3 lines on one chart. Used for questions on activity timing.

    Parameters:
        stops, crimes, calls: Data to plot
        title, xlabel, ylabel: text for the chart title and axis labels

    Returns:
        None, plots chart
    """
    stops.plot(label="Stops")
    crimes.plot(label="Crimes")
    calls.plot(label="Calls")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()