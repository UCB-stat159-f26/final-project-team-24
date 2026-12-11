def highest_force_level(data):
	"""
    Find the highest recorded force level for each incident.

    Parameters:
        data (pd.DataFrame): Use-of-force data with incident
        numbers and force levels.

    Returns:
        pd.Series: Highest numerical force level per incident,
        indexed by incident number.
    """
	levels = {"Level 1": 1, 
			  "Level 2": 2, 
			  "Level 3": 3, 
			  "Level 4": 4}
	numbers = data["Use of Force Level"].str.strip().map(levels)
	return numbers.groupby(data["Incident Number"]).max()

def force_type_percentages(data, group):
	"""
    Calculate the percentage of incidents involving each force type by group.

    Parameters:
        data (pd.DataFrame): Use-of-force data.
        group (str): Column to group incidents by.

    Returns:
        pd.DataFrame: Percentages of incidents involving each
        force type within each group.
    """
	counts = data.groupby([group, "Use of Force Type"])["Incident Number"].nunique()
	counts = counts.unstack(fill_value=0)
	totals = data.groupby(group)["Incident Number"].nunique()
	return counts.div(totals, axis=0) * 100