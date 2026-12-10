.PHONY: all env report clean

ROADUSER_OUTPUTS = outputs/images/roaduser_severity.png \
                   outputs/tables/car_involved_severity.csv \
                   outputs/tables/car_involved_severe_factors.csv \
                   outputs/tables/car_involved_factors_by_severity.csv

# Generate the analysis outputs, then execute the main report
all: report

# Create or update the project environment
env:
	conda env update --name proj3-environment --file environment.yml

# Generate the road-user severity figure and tables in one notebook run
$(ROADUSER_OUTPUTS) &: data/collision_data.csv analysis/roaduser_analysis.ipynb functions/roaduser_functions.py
	mkdir -p outputs/images outputs/tables
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace analysis/roaduser_analysis.ipynb

# Execute the main report after the analysis outputs are ready
report: main.ipynb $(ROADUSER_OUTPUTS)
	conda run --no-capture-output -n proj3-environment jupyter nbconvert --to notebook --execute --inplace main.ipynb

# Remove generated road-user outputs
clean:
	rm -f $(ROADUSER_OUTPUTS)