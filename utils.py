def is_even(n):
	return n % 2 == 0

def check_water_soil(water_level):
	if water_level < 0.5:
		use_item(Items.Water)	

def check_tilled_soil(tilled):
	if tilled != Grounds.Soil:
		till()
		
def check_harvest():
	if can_harvest():     
		harvest()
	else:
		move(North)
		
def get_movement(position, times):
	for i in range(times):
		move(position)