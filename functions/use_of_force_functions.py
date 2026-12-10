def highest_force_level(data):
	levels = {"Level 1": 1, 
			  "Level 2": 2, 
			  "Level 3": 3, 
			  "Level 4": 4}
	numbers = data["Use of Force Level"].str.strip().map(levels)
	return numbers.groupby(data["Incident Number"]).max()