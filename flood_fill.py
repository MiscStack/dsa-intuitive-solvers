class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        
        original_color = image[sr][sc]
        if original_color == color:
            return image
        self.dfs(image, sr, sc, original_color, color)
        return image
    
    def dfs(self, image: list[list[int]], sr: int, sc: int, original_color: int, color: int):
        if sr < 0 or sr == len(image) or sc < 0 or sc == len(image[0]) or image[sr][sc] != original_color:
            return
        
        image[sr][sc] = color

        self.dfs (image, sr + 1, sc, original_color, color)
        self.dfs (image, sr, sc + 1, original_color, color)
        self.dfs (image, sr - 1, sc, original_color, color)
        self.dfs (image, sr, sc - 1, original_color, color)
