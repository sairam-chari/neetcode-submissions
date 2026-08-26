class Solution {
public:
    void bfs(int i, int j, vector<vector<bool>> &visited,vector<vector<char>>& grid ){
        vector<int> dirs = {-1,+1};
        for (auto d : dirs){
            if (0 <= i+d && i+d <visited.size() && !visited[i+d][j] && grid[i+d][j]-'0'==1 ){
                visited[i+d][j]=true;
                bfs( i+d, j, visited,grid );
            }
            if (0 <= j+d && j+d <visited[0].size() && !visited[i][j+d] && grid[i][j+d]-'0'==1){
                visited[i][j+d]=true;
                bfs( i, j+d, visited,grid );
            }
        }


    }
    int numIslands(vector<vector<char>>& grid) {
        int n = 0;
         vector<vector<bool>> visited (grid.size(),vector<bool>(grid[0].size()));
        for (int i=0;i<grid.size();i++){
            for (int j=0; j<grid[0].size();j++)

            if (!visited[i][j] && grid[i][j]-'0'==1){
                n+=1;
                bfs(i,j,visited,grid);
            }

        }
        return n;
    }
};
