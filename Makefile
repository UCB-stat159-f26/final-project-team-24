.PHONY: all env report clean

ROADUSER_OUTPUTS = outputs/images/roaduser_severity.png \
                   outputs/tables/car_involved_severity.csv \
                   outputs/tables/car_involved_severe_factors.csv \
                   outputs/tables/car_involved_factors_by_severity.csv

POLICE_OUTPUTS = outputs/images/monthly_police_activity.png \
                 outputs/images/weekday_police_activity.png \
                 outputs/images/hourly_police_activity.png \
                 outputs/images/stops_per_100_calls.png \
                 outputs/tables/late_night_stop_outcomes.csv \
                 outputs/tables/police_activity_stats.csv

FORCE_OUTPUTS = outputs/images/use_of_force_types.png \
                outputs/images/force_levels_by_age.png \
                outputs/images/force_types_by_year.png \
                outputs/tables/force_levels_by_age.csv \
                outputs/tables/force_by_race.csv \
                outputs/tables/force_types_by_year.csv \
                outputs/tables/force_types_by_block.csv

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

# Generate use of force figures and tables
$(FORCE_OUTPUTS) &: data/use_of_force.csv analysis/use_of_force_analysis.ipynb functions/use_of_force_functions.py
	mkdir -p outputs/images outputs/tables
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace analysis/use_of_force_analysis.ipynb

# Generate the call source figure
CALL_SOURCE_FIGURE := outputs/images/call_source_by_type.png
$(CALL_SOURCE_FIGURE): data/calls_for_service.csv analysis/call_source_by_type.ipynb functions/call_source_functions.py
	mkdir -p outputs/images
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace analysis/call_source_by_type.ipynb

# Execute the main report after the analysis outputs are ready
report: main.ipynb $(ROADUSER_OUTPUTS) $(POLICE_OUTPUTS) $(FORCE_OUTPUTS) $(CALL_SOURCE_FIGURE)
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace main.ipynb

# Remove generated outputs
clean:
	rm -f $(ROADUSER_OUTPUTS) $(POLICE_OUTPUTS) $(FORCE_OUTPUTS) $(CALL_SOURCE_FIGURE)