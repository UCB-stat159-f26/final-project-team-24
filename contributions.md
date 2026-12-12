# Contributions and Reflections

## Author Contributions

- **Kristen Li** analyzed collision severity by road user involvement, wrote and tested reusable analysis functions, and generated the severity figure and collision factor tables. She also configured the Conda environment and added Makefile targets for project setup and notebook execution.
- **Matthew Chang** did analysis for police stop activity, including creating functions, graphs, and interpretation. He also set up the main project structure, main report and README file structure and built out the Makefile for stop activity.
- **Jingwei Chen** used Python to compare the shares of `911 Call` and `Telephone` records across the five most common call types. He created the chart and wrote and tested a function to calculate the percentages for each call type.
- **Vianna Galindo** analyzed use-of-force incidents by creating and interpreting figures and tables comparing force types and levels across subject age, race, year, and location. She also wrote and tested reusable analysis functions, created the use-of-force data codebook, and added Makefile targets to automate her analysis.

## Reflections

- **Jingwei Chen** — I learned to check what a label means before interpreting it. I kept the label `Telephone` in the report because I could not confirm which number those callers dialed. When I reviewed my first test, I noticed that both call types had four records, so the test could pass even if the function reused the same denominator for both rows. I added a second test with row totals of three and ten to check that each percentage uses the total for its own call type.