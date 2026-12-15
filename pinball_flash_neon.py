import math
import random
import tkinter as tk


class CyberNeonBarFlashApp:

  def __init__(self, root):
    self.root = root
    self.root.title("CYBER NEON BAR // REACTIVE FLASH")
    self.root.resizable(False, False)

    # Cyber Neon Color Palette (Violet Wall + Electric Gold Contrast)
    self.BG_VOID = "#05050a"
    self.GRID_COLOR = "#130b24"
    self.NEON_CYAN = "#ffd000"        # Electric Gold Bar
    self.NEON_CYAN_GLOW = "#524300"   # Warm Amber Bar Glow
    self.NEON_PURPLE = "#9d00ff"      # Vivid Violet Wall/Border
    self.NEON_LIME = "#39ff14"        # Acid Lime HUD & Flash

    # Cycling Neon Ball Colors (Core, Outer Glow)
    self.ball_colors = [
        ("#ff007f", "#59002c"),  # Hot Magenta
        ("#00f3ff", "#004d59"),  # Electric Cyan
        ("#39ff14", "#125206"),  # Acid Lime
        ("#ffd000", "#524300"),  # Cyber Gold
        ("#ff5e00", "#592100"),  # Neon Orange
    ]
    self.ball_color_idx = 0

    # Window & Physics Constants
    self.WIDTH = 500
    self.HEIGHT = 620
    self.BAR_WIDTH = 120
    self.BAR_HEIGHT = 14
    self.BAR_SPEED = 11
    self.BALL_RADIUS = 11
    self.GRAVITY = 0.24
    self.MAX_SPEED = 24

    # Setup Canvas
    self.canvas = tk.Canvas(
        root,
        width=self.WIDTH,
        height=self.HEIGHT,
        bg=self.BG_VOID,
        highlightthickness=3,
        highlightbackground=self.NEON_PURPLE,
    )
    self.canvas.pack()

    # Draw Background Cyber Grid
    self.draw_cyber_grid()

    # Game & Flash State
    self.score = 0
    self.game_over = False
    self.left_pressed = False
    self.right_pressed = False
    self.bar_flash_timer = 0
    self.border_flash_timer = 0
    self.shockwaves = []

    # HUD Score
    self.score_text = self.canvas.create_text(
        20,
        20,
        anchor="nw",
        text=f"SCORE // {self.score:05d}",
        fill=self.NEON_LIME,
        font=("Courier", 16, "bold"),
    )

    # Horizontal Bar (Outer Glow + Bright Core)
    bx = (self.WIDTH - self.BAR_WIDTH) / 2
    by = self.HEIGHT - 50
    self.bar_glow = self.canvas.create_rectangle(
        bx - 6,
        by - 6,
        bx + self.BAR_WIDTH + 6,
        by + self.BAR_HEIGHT + 6,
        fill=self.NEON_CYAN_GLOW,
        outline="",
    )
    self.bar = self.canvas.create_rectangle(
        bx,
        by,
        bx + self.BAR_WIDTH,
        by + self.BAR_HEIGHT,
        fill=self.NEON_CYAN,
        outline="#ffffff",
        width=1,
    )

    # Bouncing Ball (Outer Glow + Dynamic Neon Core)
    core_col, glow_col = self.ball_colors[self.ball_color_idx]
    self.ball_glow = self.canvas.create_oval(
        0, 0, 0, 0, fill=glow_col, outline=""
    )
    self.ball = self.canvas.create_oval(
        0, 0, 0, 0, fill=core_col, outline="#ffffff", width=1
    )
    self.reset_ball()

    # Keyboard Controls (Left/Right arrows to slide bar, Space to pulse/restart)
    self.root.bind("<Left>", lambda e: setattr(self, "left_pressed", True))
    self.root.bind(
        "<KeyRelease-Left>", lambda e: setattr(self, "left_pressed", False)
    )
    self.root.bind("<Right>", lambda e: setattr(self, "right_pressed", True))
    self.root.bind(
        "<KeyRelease-Right>", lambda e: setattr(self, "right_pressed", False)
    )
    self.root.bind("<space>", self.on_space)

    self.update()

  def cycle_ball_color(self):
    """Advances the ball and its outer glow to the next neon color."""
    self.ball_color_idx = (self.ball_color_idx + 1) % len(self.ball_colors)
    core, glow = self.ball_colors[self.ball_color_idx]
    self.canvas.itemconfig(self.ball, fill=core)
    self.canvas.itemconfig(self.ball_glow, fill=glow)

  def draw_cyber_grid(self):
    step = 40
    for x in range(0, self.WIDTH + step, step):
      self.canvas.create_line(x, 0, x, self.HEIGHT, fill=self.GRID_COLOR)
    for y in range(0, self.HEIGHT + step, step):
      self.canvas.create_line(0, y, self.WIDTH, y, fill=self.GRID_COLOR)

  def reset_ball(self):
    self.bx = self.WIDTH / 2
    self.by = 100
    self.bdx = random.choice([-4.5, -3.5, 3.5, 4.5])
    self.bdy = 2.5
    self.update_ball_graphic()

  def update_ball_graphic(self):
    gr = self.BALL_RADIUS + 5
    r = self.BALL_RADIUS
    self.canvas.coords(
        self.ball_glow,
        self.bx - gr,
        self.by - gr,
        self.bx + gr,
        self.by + gr,
    )
    self.canvas.coords(
        self.ball,
        self.bx - r,
        self.by - r,
        self.bx + r,
        self.by + r,
    )

  def trigger_flash(self, hit_x, hit_y):
    """Triggers neon flash on the bar, border, and spawns an expanding shockwave."""
    self.bar_flash_timer = 10
    self.border_flash_timer = 8

    wave_id = self.canvas.create_oval(
        hit_x - 8,
        hit_y - 8,
        hit_x + 8,
        hit_y + 8,
        outline=self.NEON_LIME,
        width=3,
    )
    self.shockwaves.append(
        {"id": wave_id, "x": hit_x, "y": hit_y, "r": 8, "life": 12}
    )

  def update_effects(self):
    """Fades out neon flash effects and expands shockwaves."""
    x1, y1, x2, y2 = self.canvas.coords(self.bar)
    if self.bar_flash_timer > 0:
      self.bar_flash_timer -= 1
      self.canvas.coords(self.bar_glow, x1 - 10, y1 - 10, x2 + 10, y2 + 10)
      self.canvas.itemconfig(self.bar_glow, fill=self.NEON_LIME)
      self.canvas.itemconfig(self.bar, fill="#ffffff")
    else:
      self.canvas.coords(self.bar_glow, x1 - 6, y1 - 6, x2 + 6, y2 + 6)
      self.canvas.itemconfig(self.bar_glow, fill=self.NEON_CYAN_GLOW)
      self.canvas.itemconfig(self.bar, fill=self.NEON_CYAN)

    if self.border_flash_timer > 0:
      self.border_flash_timer -= 1
      self.canvas.config(highlightbackground=self.NEON_CYAN)
      self.canvas.itemconfig(self.score_text, fill="#ffffff")
    else:
      self.canvas.config(highlightbackground=self.NEON_PURPLE)
      self.canvas.itemconfig(self.score_text, fill=self.NEON_LIME)

    for wave in self.shockwaves[:]:
      wave["r"] += 4.5
      wave["life"] -= 1
      if wave["life"] <= 0:
        self.canvas.delete(wave["id"])
        self.shockwaves.remove(wave)
      else:
        r = wave["r"]
        color = self.NEON_CYAN if wave["life"] < 6 else self.NEON_LIME
        self.canvas.coords(
            wave["id"],
            wave["x"] - r,
            wave["y"] - r,
            wave["x"] + r,
            wave["y"] + r,
        )
        self.canvas.itemconfig(wave["id"], outline=color)

  def on_space(self, event=None):
    """Restarts on Game Over, or triggers a manual neon pulse flash during play."""
    if self.game_over:
      self.score = 0
      self.game_over = False
      self.canvas.itemconfig(self.score_text, text=f"SCORE // {self.score:05d}")
      self.canvas.delete("gameover")
      for wave in self.shockwaves:
        self.canvas.delete(wave["id"])
      self.shockwaves.clear()
      self.reset_ball()
      self.update()
    else:
      x1, y1, x2, y2 = self.canvas.coords(self.bar)
      self.trigger_flash((x1 + x2) / 2, y1)

  def update(self):
    if self.game_over:
      return

    # 1. Move Horizontal Bar
    dx_bar = 0
    if self.left_pressed:
      dx_bar -= self.BAR_SPEED
    if self.right_pressed:
      dx_bar += self.BAR_SPEED

    if dx_bar != 0:
      self.canvas.move(self.bar, dx_bar, 0)
      self.canvas.move(self.bar_glow, dx_bar, 0)
      x1, y1, x2, y2 = self.canvas.coords(self.bar)
      if x1 < 0:
        self.canvas.move(self.bar, -x1, 0)
        self.canvas.move(self.bar_glow, -x1, 0)
      elif x2 > self.WIDTH:
        self.canvas.move(self.bar, self.WIDTH - x2, 0)
        self.canvas.move(self.bar_glow, self.WIDTH - x2, 0)

    # 2. Apply Gravity & Move Ball
    self.bdy += self.GRAVITY
    self.bx += self.bdx
    self.by += self.bdy

    # 3. Wall Collisions (Left, Right, Top)
    if self.bx - self.BALL_RADIUS <= 0:
      self.bx = self.BALL_RADIUS
      self.bdx = abs(self.bdx)
    elif self.bx + self.BALL_RADIUS >= self.WIDTH:
      self.bx = self.WIDTH - self.BALL_RADIUS
      self.bdx = -abs(self.bdx)

    if self.by - self.BALL_RADIUS <= 0:
      self.by = self.BALL_RADIUS
      self.bdy = abs(self.bdy)

    # 4. Horizontal Bar Collision + Reactive Flash + Ball Color Cycle
    x1, y1, x2, y2 = self.canvas.coords(self.bar)
    if (
        self.by + self.BALL_RADIUS >= y1
        and self.by - self.BALL_RADIUS <= y2
        and self.bx + self.BALL_RADIUS >= x1
        and self.bx - self.BALL_RADIUS <= x2
        and self.bdy > 0
    ):
      self.by = y1 - self.BALL_RADIUS
      # High-energy reactive launch + transfer horizontal momentum from moving bar
      self.bdy = -15.5
      hit_offset = self.bx - ((x1 + x2) / 2)
      self.bdx += (hit_offset * 0.11) + (dx_bar * 0.25)

      self.score += 10
      self.canvas.itemconfig(self.score_text, text=f"SCORE // {self.score:05d}")
      self.trigger_flash(self.bx, y1)
      self.cycle_ball_color()

    # Cap max speed
    speed = math.hypot(self.bdx, self.bdy)
    if speed > self.MAX_SPEED:
      scale = self.MAX_SPEED / speed
      self.bdx *= scale
      self.bdy *= scale

    self.update_ball_graphic()
    self.update_effects()

    # 5. Game Over Check
    if self.by - self.BALL_RADIUS > self.HEIGHT:
      self.game_over = True
      self.canvas.create_text(
          self.WIDTH / 2,
          self.HEIGHT / 2,
          text="SYSTEM OVERLOAD // BALL DRAINED\n[ PRESS SPACE TO REBOOT ]",
          fill="#ff007f",
          font=("Courier", 16, "bold"),
          justify="center",
          tags="gameover",
      )
      return

    self.root.after(16, self.update)


if __name__ == "__main__":
  root = tk.Tk()
  app = CyberNeonBarFlashApp(root)
  root.mainloop()
