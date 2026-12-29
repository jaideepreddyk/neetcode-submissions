class Solution:
    def numIslands(self, grid) -> int:
             island_list = []
             self.validateIsland(grid,0,0,set(),island_list)
             return len(island_list)

    def validateIsland(self, grid, i, j, visited, island_tracker, zero_list = [], active_island = 0):
        # EDGE CASES 
        
        # boundary conditions
        if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[i]):
            return 
        
        curr_cord = (i,j)     
        # already visited
        if curr_cord in visited:
            return 
        
        visited.add(curr_cord) 

        if grid[i][j] == "1":
            if active_island and len(island_tracker) > 0:
                island_tracker[-1].append(curr_cord)
            else:
                island_tracker.append([curr_cord])
        else:
            if active_island:
                zero_list.append(curr_cord)
                return   

        # movement calls
        # right
        self.validateIsland(grid, i, j+1, visited, island_tracker, zero_list, int(grid[i][j]))
        # left
        self.validateIsland(grid, i, j-1, visited, island_tracker, zero_list, int(grid[i][j]))
        # up
        self.validateIsland(grid, i+1, j, visited, island_tracker, zero_list, int(grid[i][j]))
        # down
        self.validateIsland(grid, i-1, j, visited, island_tracker, zero_list, int(grid[i][j]))

        if zero_list and not active_island:
            x,y = zero_list.pop()
            visited.remove((x,y))
            self.validateIsland(grid, x, y, visited, island_tracker, zero_list, 0)
        
        return





        