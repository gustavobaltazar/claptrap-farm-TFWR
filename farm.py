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
	pumpkin_area = get_world_size() // 2
	total_pumpkins = pumpkin_area * pumpkin_area
	
	for row in range(get_world_size()):
		pumpkin_inline = 0

		for col in range(get_world_size()):
			if pumpkin_inline < pumpkin_area and get_ground_type() != Entities.Pumpkin and total_pumpkins > 0:
				utils.check_tilled_soil(get_ground_type())
				plant(Entities.Pumpkin)
				pumpkin_inline += 1
				total_pumpkins -= 1
				
			move(East)
		move(North)