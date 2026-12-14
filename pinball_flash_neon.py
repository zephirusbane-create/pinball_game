import math
import random
import tkinter as tk


class CyberNeonPinballApp:

  def __init__(self, root):
    self.root = root
    self.root.title("CYBER NEON PINBALL // REACTIVE FLASH")
    self.root.resizable(False, False)

    # Palette Cyber Neon
    self.BG_VOID = "#05050a"
    self.GRID_COLOR = "#111126"
    self.NEON_CYAN = "#00f3ff"
    self.NEON_CYAN_GLOW = "#004d59"
    self.NEON_MAGENTA = "#ff007f"
    self.NEON_MAGENTA_GLOW = "#59002c"
    self.NEON_PURPLE = "#b026ff"
    self.NEON_PURPLE_GLOW = "#3b0a59"
    self.NEON_LIME = "#39ff14"

    # Dimensioni e Fisica Reattiva
    self.WIDTH = 500
    self.HEIGHT = 650
    self.BALL_RADIUS = 11
    self.GRAVITY = 0.22
    self.MAX_SPEED = 26

    # Geometria Flipper (Braccia)
    self.FLIPPER_LEN = 95
    self.FLIPPER_THICKNESS = 12
    self.REST_ANGLE = 28
    self.ACTIVE_ANGLE = -32
    self.FLIP_SPEED = 22

    # Canvas principale
    self.canvas = tk.Canvas(
        root,
        width=self.WIDTH,
        height=self.HEIGHT,
        bg=self.BG_VOID,
        highlightthickness=3,
        highlightbackground=self.NEON_PURPLE,
    )
    self.canvas.pack()

    # Griglia di sfondo
    self.draw_cyber_grid()

    # Stato di gioco e Timer Flash
    self.score = 0
    self.game_over = False
    self.left_pressed = False
    self.right_pressed = False
    self.left_flash_timer = 0
    self.right_flash_timer = 0
    self.border_flash_timer = 0
    self.shockwaves = []

    # Coordinate perni e angoli flipper
    self.left_pivot = (135, 560)
    self.right_pivot = (365, 560)
    self.left_angle = self.REST_ANGLE
    self.right_angle = 180 - self.REST_ANGLE

    # Sponde laterali al neon
    self.walls = [
        ((30, 440), self.left_pivot),
        ((470, 440), self.right_pivot),
    ]
    for p1, p2 in self.walls:
      self.canvas.create_line(
          p1[0],
          p1[1],
          p2[0],
          p2[1],
          fill=self.NEON_PURPLE_GLOW,
          width=16,
          capstyle=tk.ROUND,
      )
      self.canvas.create_line(
          p1[0],
          p1[1],
          p2[0],
          p2[1],
          fill=self.NEON_PURPLE,
          width=6,
          capstyle=tk.ROUND,
      )

    # Punteggio HUD
    self.score_text = self.canvas.create_text(
        20,
        20,
        anchor="nw",
        text=f"SCORE // {self.score:05d}",
        fill=self.NEON_LIME,
        font=("Courier", 16, "bold"),
    )

    # Disegno Flipper (Alone + Nucleo)
    self.left_flipper_glow = self.canvas.create_line(
        0,
        0,
        0,
        0,
        fill=self.NEON_CYAN_GLOW,
        width=self.FLIPPER_THICKNESS + 10,
        capstyle=tk.ROUND,
    )
    self.left_flipper_id = self.canvas.create_line(
        0,
        0,
        0,
        0,
        fill=self.NEON_CYAN,
        width=self.FLIPPER_THICKNESS,
        capstyle=tk.ROUND,
    )

    self.right_flipper_glow = self.canvas.create_line(
        0,
        0,
        0,
        0,
        fill=self.NEON_CYAN_GLOW,
        width=self.FLIPPER_THICKNESS + 10,
        capstyle=tk.ROUND,
    )
    self.right_flipper_id = self.canvas.create_line(
        0,
        0,
        0,
        0,
        fill=self.NEON_CYAN,
        width=self.FLIPPER_THICKNESS,
        capstyle=tk.ROUND,
    )

    # Perni luminosi
    for px, py in (self.left_pivot, self.right_pivot):
      self.canvas.create_oval(
          px - 5, py - 5, px + 5, py + 5, fill="#ffffff", outline=""
      )

    # Pallina (Alone + Nucleo)
    self.ball_glow = self.canvas.create_oval(
        0, 0, 0, 0, fill=self.NEON_MAGENTA_GLOW, outline=""
    )
    self.ball = self.canvas.create_oval(
        0, 0, 0, 0, fill=self.NEON_MAGENTA, outline="#ffffff", width=1
    )
    self.reset_ball()

    # Controlli tastiera
    self.root.bind("<Left>", lambda e: setattr(self, "left_pressed", True))
    self.root.bind(
        "<KeyRelease-Left>", lambda e: setattr(self, "left_pressed", False)
    )
    self.root.bind("<Right>", lambda e: setattr(self, "right_pressed", True))
    self.root.bind(
        "<KeyRelease-Right>", lambda e: setattr(self, "right_pressed", False)
    )
    self.root.bind("<space>", self.restart_game)

    self.update()

  def draw_cyber_grid(self):
    step = 40
    for x in range(0, self.WIDTH + step, step):
      self.canvas.create_line(x, 0, x, self.HEIGHT, fill=self.GRID_COLOR)
    for y in range(0, self.HEIGHT + step, step):
      self.canvas.create_line(0, y, self.WIDTH, y, fill=self.GRID_COLOR)

  def reset_ball(self):
    self.bx = random.randint(150, 350)
    self.by = 80
    self.bdx = random.choice([-2.5, 2.5])
    self.bdy = 1.0
    self.update_ball_graphic()

  def update_ball_graphic(self):
    glow_r = self.BALL_RADIUS + 5
    self.canvas.coords(
        self.ball_glow,
        self.bx - glow_r,
        self.by - glow_r,
        self.bx + glow_r,
        self.by + glow_r,
    )
    self.canvas.coords(
        self.ball,
        self.bx - self.BALL_RADIUS,
        self.by - self.BALL_RADIUS,
        self.bx + self.BALL_RADIUS,
        self.by + self.BALL_RADIUS,
    )

  def spawn_impact_flash(self, x, y, side):
    """Attiva il flash neon sul flipper, sul bordo e crea un'onda d'urto."""
    if side == "left":
      self.left_flash_timer = 10
    elif side == "right":
      self.right_flash_timer = 10

    self.border_flash_timer = 8

    # Crea onda d'urto circolare nel punto di contatto
    wave_id = self.canvas.create_oval(
        x - 8,
        y - 8,
        x + 8,
        y + 8,
        outline=self.NEON_LIME,
        width=3,
    )
    self.shockwaves.append({"id": wave_id, "x": x, "y": y, "r": 8, "life": 12})

  def update_effects(self):
    """Aggiorna e dissolve gradualmente i flash e le onde d'urto."""
    # Flash Flipper Sinistro
    if self.left_flash_timer > 0:
      self.left_flash_timer -= 1
      self.canvas.itemconfig(
          self.left_flipper_glow,
          fill=self.NEON_LIME,
          width=self.FLIPPER_THICKNESS + 20,
      )
      self.canvas.itemconfig(self.left_flipper_id, fill="#ffffff")
    else:
      self.canvas.itemconfig(
          self.left_flipper_glow,
          fill=self.NEON_CYAN_GLOW,
          width=self.FLIPPER_THICKNESS + 10,
      )
      self.canvas.itemconfig(
          self.left_flipper_id,
          fill="#ffffff" if self.left_pressed else self.NEON_CYAN,
      )

    # Flash Flipper Destro
    if self.right_flash_timer > 0:
      self.right_flash_timer -= 1
      self.canvas.itemconfig(
          self.right_flipper_glow,
          fill=self.NEON_LIME,
          width=self.FLIPPER_THICKNESS + 20,
      )
      self.canvas.itemconfig(self.right_flipper_id, fill="#ffffff")
    else:
      self.canvas.itemconfig(
          self.right_flipper_glow,
          fill=self.NEON_CYAN_GLOW,
          width=self.FLIPPER_THICKNESS + 10,
      )
      self.canvas.itemconfig(
          self.right_flipper_id,
          fill="#ffffff" if self.right_pressed else self.NEON_CYAN,
      )

    # Flash Bordo Finestra e Punteggio
    if self.border_flash_timer > 0:
      self.border_flash_timer -= 1
      self.canvas.config(highlightbackground=self.NEON_CYAN)
      self.canvas.itemconfig(self.score_text, fill="#ffffff")
    else:
      self.canvas.config(highlightbackground=self.NEON_PURPLE)
      self.canvas.itemconfig(self.score_text, fill=self.NEON_LIME)

    # Espansione onde d'urto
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

  def get_flipper_tip(self, pivot, angle_deg):
    rad = math.radians(angle_deg)
    tx = pivot[0] + self.FLIPPER_LEN * math.cos(rad)
    ty = pivot[1] + self.FLIPPER_LEN * math.sin(rad)
    return (tx, ty)

  def collide_segment(
      self,
      p1,
      p2,
      thickness,
      angular_vel=0.0,
      pivot=None,
      is_flipper=False,
      side=None,
  ):
    vx, vy = p2[0] - p1[0], p2[1] - p1[1]
    wx, wy = self.bx - p1[0], self.by - p1[1]

    seg_len_sq = vx * vx + vy * vy
    t = max(0.0, min(1.0, (wx * vx + wy * vy) / seg_len_sq))

    closest_x = p1[0] + t * vx
    closest_y = p1[1] + t * vy

    dist_x = self.bx - closest_x
    dist_y = self.by - closest_y
    dist = math.hypot(dist_x, dist_y)
    min_dist = self.BALL_RADIUS + (thickness / 2)

    if dist < min_dist and dist > 0:
      nx, ny = dist_x / dist, dist_y / dist

      overlap = min_dist - dist
      self.bx += nx * (overlap + 1.5)
      self.by += ny * (overlap + 1.5)

      surf_vx, surf_vy = 0.0, 0.0
      is_swinging = False
      if is_flipper and angular_vel != 0 and pivot is not None:
        is_swinging = True
        rx = closest_x - pivot[0]
        ry = closest_y - pivot[1]
        omega = math.radians(angular_vel)
        surf_vx = -omega * ry * 2.2
        surf_vy = omega * rx * 2.2

      rel_vx = self.bdx - surf_vx
      rel_vy = self.bdy - surf_vy
      vel_along_normal = rel_vx * nx + rel_vy * ny

      if vel_along_normal < 0:
        restitution = 1.15 if is_flipper else 0.75
        impulse = -(1 + restitution) * vel_along_normal
        self.bdx += impulse * nx
        self.bdy += impulse * ny

        if is_swinging and self.bdy > -14:
          self.bdy = -16.5

        if is_flipper:
          self.score += 10
          self.canvas.itemconfig(
              self.score_text, text=f"SCORE // {self.score:05d}"
          )
          self.spawn_impact_flash(closest_x, closest_y, side)

  def restart_game(self, event=None):
    if self.game_over:
      self.score = 0
      self.game_over = False
        def restart_game(self, event=None):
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

  def update(self):
    if self.game_over:
      return

    # 1. Aggiorna angolo flipper sinistro
    target_left = self.ACTIVE_ANGLE if self.left_pressed else self.REST_ANGLE
    prev_left = self.left_angle
    if self.left_angle > target_left:
      self.left_angle = max(target_left, self.left_angle - self.FLIP_SPEED)
    elif self.left_angle < target_left:
      self.left_angle = min(target_left, self.left_angle + self.FLIP_SPEED)
    left_ang_vel = self.left_angle - prev_left

    # 2. Aggiorna angolo flipper destro
    target_right = (
        180 - self.ACTIVE_ANGLE
        if self.right_pressed
        else 180 - self.REST_ANGLE
    )
    prev_right = self.right_angle
    if self.right_angle < target_right:
      self.right_angle = min(target_right, self.right_angle + self.FLIP_SPEED)
    elif self.right_angle > target_right:
      self.right_angle = max(target_right, self.right_angle - self.FLIP_SPEED)
    right_ang_vel = self.right_angle - prev_right

    # Aggiorna posizione grafica flipper
    left_tip = self.get_flipper_tip(self.left_pivot, self.left_angle)
    right_tip = self.get_flipper_tip(self.right_pivot, self.right_angle)

    self.canvas.coords(self.left_flipper_glow, *self.left_pivot, *left_tip)
    self.canvas.coords(self.left_flipper_id, *self.left_pivot, *left_tip)
    self.canvas.coords(self.right_flipper_glow, *self.right_pivot, *right_tip)
    self.canvas.coords(self.right_flipper_id, *self.right_pivot, *right_tip)

    # 3. Fisica a 3 sotto-step
    steps = 3
    for _ in range(steps):
      self.bdy += self.GRAVITY / steps
      self.bx += self.bdx / steps
      self.by += self.bdy / steps

      if self.bx - self.BALL_RADIUS <= 0:
        self.bx = self.BALL_RADIUS
        self.bdx = abs(self.bdx) * 0.85
      elif self.bx + self.BALL_RADIUS >= self.WIDTH:
        self.bx = self.WIDTH - self.BALL_RADIUS
        self.bdx = -abs(self.bdx) * 0.85

      if self.by - self.BALL_RADIUS <= 0:
        self.by = self.BALL_RADIUS
        self.bdy = abs(self.bdy) * 0.85

      for p1, p2 in self.walls:
        self.collide_segment(p1, p2, thickness=6)

      self.collide_segment(
          self.left_pivot,
          left_tip,
          self.FLIPPER_THICKNESS,
          left_ang_vel / steps,
          self.left_pivot,
          is_flipper=True,
          side="left",
      )
      self.collide_segment(
          self.right_pivot,
          right_tip,
          self.FLIPPER_THICKNESS,
          right_ang_vel / steps,
          self.right_pivot,
          is_flipper=True,
          side="right",
      )

    speed = math.hypot(self.bdx, self.bdy)
    if speed > self.MAX_SPEED:
      scale = self.MAX_SPEED / speed
      self.bdx *= scale
      self.bdy *= scale

    self.update_ball_graphic()
    self.update_effects()

    # 4. Controllo Game Over
    if self.by - self.BALL_RADIUS > self.HEIGHT:
      self.game_over = True
      self.canvas.create_text(
          self.WIDTH / 2,
          self.HEIGHT / 2,
          text="SYSTEM OVERLOAD // BALL DRAINED\n[ PRESS SPACE TO REBOOT ]",
          fill=self.NEON_MAGENTA,
          font=("Courier", 16, "bold"),
          justify="center",
          tags="gameover",
      )
      return

    self.root.after(16, self.update)


if __name__ == "__main__":
  root = tk.Tk()
  app = CyberNeonPinballApp(root)
  root.mainloop()
