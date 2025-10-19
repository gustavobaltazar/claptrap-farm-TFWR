import utils
def plant_carrot():
	if not utils.is_even(get_pos_x()) or not utils.is_even(get_pos_y()) or not utils.is_even(get_pos_x()) == utils.is_even(get_pos_y()):
		utils.check_tilled_soil(get_ground_type())
		utils.check_water_soil(get_water())
		plant(Entities.Carrot)


def plant_trees():
	if utils.is_even(get_pos_x()) and utils.is_even(get_pos_y()):
		utils.check_water_soil(get_water())
		plant(Entities.Tree)
		
def plant_grass():
	if not utils.is_even(get_pos_x()) or not utils.is_even(get_pos_y()) or not utils.is_even(get_pos_x()) == utils.is_even(get_pos_y()):
		utils.check_water_soil(get_water())
		plant(Entities.Grass)
		
def plant_pumpkin():
	pumpkin_area = (get_world_size()) // 2
	pumpkin_counts = pumpkin_area
	
	for col in range(get_world_size()):    
		for row in range(get_world_size()):
			if get_ground_type() != Entities.Pumpkin and pumpkin_counts != 0:
				utils.check_tilled_soil(get_ground_type())
				plant(Entities.Pumpkin)
				pumpkin_counts -= 1
			move(East)
		move(North) 