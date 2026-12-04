from analysis.roaduser_functions import classify_road_users

def test_collision_involving_a_pedestrian():
    # Test that collisions involving pedestrians are marked correctly
    group = classify_road_users("1 Car, 1 Pedestrian")
    assert group == "Pedestrian, no bicyclist"

def test_collision_involving_a_bicyclist():
    # Test that collisions involving bicyclists are marked correctly
    group = classify_road_users("1 Bicycle, 1 Car")
    assert group == "Bicyclist, no pedestrian"

def test_electric_bike_counts_as_bicycle():
    # Test that collisions involving electric bikes are included w/ bicyclists
    group = classify_road_users("1 Electric Bike")
    assert group == "Bicyclist, no pedestrian"

def test_collision_involving_both():
    # Test that collisions involving both are marked as both
    group = classify_road_users("1 Bicycle, 1 Pedestrian")
    assert group == "Both"

def test_motorcycle_counts_as_neither():
    # Test that collisions involving motorcycles are marked as neither
    group = classify_road_users("1 Motorcycle")
    assert group == "Neither"