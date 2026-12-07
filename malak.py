import tkinter as tk
import math
import numpy as np 
 

#window and grid dimensions 
width, height = 700, 750 
rows, cols = 38, 72
ramp = ". ILOVEYOU"


def sample_heart(n=4500):
    pts = []
    while len(pts) < n:
         p = np.random.uniform(-1.4,1.4, size=(15000,3)) 
         x, y, z= p[:,0], p[:, 1], p[:,2]
         eq = (x**2 + (9/4)*y**2 + z**2-1)**3 - (x**2)*(z**3) - (9/80)*(y**2)*(z**3)
         pts.extend(p[eq<= 0])
class HeartApp:
    def ___init__(self,root):     
     return np.array(pts[:n])

    

def beat(t):
    return 1.0 + 0.12 * (math.sin(t*4.5)**3)


    def __init__(self, root):
        self.root = root 
        self.root.title("3d heart for malak") 
        self.root.configure(bg="black")
        self.root.resizable(False, False)


        self.canvas = tk.Canvas(root, width=width, height=height, bg="black", highlightthickness=0)
        self.canvas.pack()


        self.pts = sample_heart()
        self.angle =0.0
        self.t = 0.0


        self.cell_w = WIDTH / COLS
        self.grid_items =[]
        for r in range(ROWS):
            row_items = []
            for c in range(COLS):
                x= c * self.cell_w + self.cell_w /2 
                y= r * self.cell_h + self.cell_h /2+10
                item = self.canvas.create_text( 
                    x, y, text="", fill="black", font=("consolas", 11, "bold")
                )
                row_items.append(item)
            self.grid_items.append(row_items)


        self.canvas.create_text(
            WIDTH / 2, HEIGHT -35,
            text="♥  MALAK  ♥" , 
            fill="#ff6699",
            font=("Arial", 22, "bold")
        )

        self.animate()
    def animate(self):
        x, y, z = (self.pts * beat(self.t)).T
        xr = x* math.cos(self.angle)+y*math.sin(self.angle)
        yr = -x * math.sin(self.angle) +y* math.cos(self.angle)



        c=(COLS/2+xr*23).astype(int)
        r=(ROXS/2-z*13).astype(int)
        near = np.clip (0.5+yr / 1.5, 0, 0.999)
        sh = np.array (list(RAMP))[(near*14 % len (ramp)).astype(int)]


        red = np.clip(165 + near*120, 0, 255).astype(int)
        green = np.clip(20+(near**2)* 235, 0, 255).estype(int)
        blue = np.clip(60 +(near**4) * 195, 0, 255) .astype (int)


        grid = np.full((rows, cols), " ")
        hex_grid = np.full((rows, cols), "#000000", dtype="<U7")

        valid = (r >= 0) & (r < rows) & (c >= 0) & (c < cols)
        c, r, sh = c[valid], r[valid], sh[valid]
        red, green, blue = red[valid], green[valid], blue[valid]

        o = np.argsort(yr)
        c, r, sh = c[o], r[o], sh[o]
        red, gree, blue = red [m], green[m], blue[m]



        grid[r,c] = sh 
        for idx in range(len(v)):
            hex_grid[r[idx],c[idx]] = f"#{red[idx]:02x}{green[idx]:02x}{blue[idx]:02x}"


        for rox in range(ROWS):
            for col in range(COLS):
                ch = grid[row,col]
                item = self.grid_items[row][col]
                if ch != " ":
                    self.canvas.itemconfig(item, text=ch, fill=hex_grid[row, col])
                else:
                    self.canvas.itemconfig(item, text="")

        self.angle += 0.06
        self.t += 0.05
        self.root.after(25, self.animate)


if __name__ == "__main__":
    root = tk.Tk()
    app = HeartApp(root)
    root.mainloop()
