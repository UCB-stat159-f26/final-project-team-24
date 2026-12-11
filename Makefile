.PHONY: all env report clean

ROADUSER_OUTPUTS = outputs/images/roaduser_severity.png \
                   outputs/tables/car_involved_severity.csv \
                   outputs/tables/car_involved_severe_factors.csv \
                   outputs/tables/car_involved_factors_by_severity.csv

POLICE_OUTPUTS = outputs/images/monthly_police_activity.png \
                 outputs/images/weekday_police_activity.png \
                 outputs/images/hourly_police_activity.png \
                 outputs/images/stops_per_100_calls.png \
                 outputs/tables/late_night_stop_outcomes.csv

# Generate the analysis outputs, then execute the main report
all: report

# Create or update the project environment
env:
	conda env update --name proj3-environment --file environment.yml

# Generate the road-user severity figure and tables in one notebook run
$(ROADUSER_OUTPUTS) &: data/collision_data.csv analysis/roaduser_analysis.ipynb functions/roaduser_functions.py
	mkdir -p outputs/images outputs/tables
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace analysis/roaduser_analysis.ipynb

# Generate police activity figures and tables
$(POLICE_OUTPUTS) &: data/calls_for_service.csv data/stop_data.csv data/crime_data.csv analysis/police_activity_trends.ipynb functions/police_activity_trends_functions.py
	mkdir -p outputs/images outputs/tables
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace analysis/police_activity_trends.ipynb

# Execute the main report after the analysis outputs are ready
report: main.ipynb $(ROADUSER_OUTPUTS) $(POLICE_OUTPUTS)
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace main.ipynb

# Remove generated outputs
clean:
	rm -f $(ROADUSER_OUTPUTS) $(POLICE_OUTPUTS)