import math
import textwrap

def piece_svg(p, transform):
  color = p[0]
  size = p[1]
  dark, light = {
    'a': ('f00000', 'ff5f5f'),  # red
    'b': ('f07800', 'ffaf5f'),  # orange
    'c': ('e6e300', 'fffd5f'),  # yellow
    'd': ('00e600', '5fff5f'),  # green
    'e': ('0033cc', '5f8fff'),  # blue
    'f': ('9000cc', 'cf5fff'),  # purple
    'g': ('00d1e6', '5ff1ff'),  # cyan
  }[color]
  snippet = {
    '1': """\
      <g transform="%s">
        <path d="m -5.3,5.3 5.3,-15.88 5.3,15.88 z" style="fill:#%s;fill-opacity:1;stroke:none;"/>
        <path d="m 2.65,5.3 -2.65,-15.88 5.3,15.88 z" style="fill:#%s;fill-opacity:1;stroke:none;"/>
        <ellipse rx="0.66" ry="1.32" cx="-1.98" cy="2.65" style="fill:#000000;fill-opacity:0.5;stroke:none;"/>
      </g>""",
    '2': """\
      <g transform="%s">
        <path d="m -6.6,6.6 6.6,-19.84 6.6,19.84 z" style="fill:#%s;fill-opacity:1;stroke:none;"/>
        <path d="m 3.3,6.6 -3.3,-19.84 6.6,19.84 z" style="fill:#%s;fill-opacity:1;stroke:none;"/>
        <ellipse rx="0.66" ry="1.32" cx="-3.31" cy="3.97" style="fill:#000000;fill-opacity:0.5;stroke:none;"/>
        <ellipse rx="0.66" ry="1.32" cx="-0.66" cy="3.97" style="fill:#000000;fill-opacity:0.5;stroke:none;"/>
      </g>""",
    '3': """\
      <g transform="%s">
        <path d="m -7.94,7.94 7.938,-23.81 7.94,23.81 z" style="fill:#%s;fill-opacity:1;stroke:none;"/>
        <path d="m 3.97,7.94 -3.97,-23.81 7.94,23.81 z" style="fill:#%s;fill-opacity:1;stroke:none;"/>
        <ellipse rx="0.66" ry="1.32" cx="-4.63" cy="5.29" style="fill:#000000;fill-opacity:0.5;stroke:none;"/>
        <ellipse rx="0.66" ry="1.32" cx="-1.98" cy="5.29" style="fill:#000000;fill-opacity:0.5;stroke:none;"/>
        <ellipse rx="0.66" ry="1.32" cx="0.67" cy="5.29" style="fill:#000000;fill-opacity:0.5;stroke:none;"/>
      </g>""",
  }[size]
  return textwrap.dedent(snippet) % (transform, dark, light)

def normal_board_svg():
  angles = [math.radians(36 * (i + 0.5)) for i in range(10)]
  points = [(53 * math.cos(a), 53 * math.sin(a)) for a in angles]
  return '<polygon points="%s" style="fill:white;stroke:white;stroke-width:20;stroke-linejoin:round;"/>' % (' '.join('%.2f,%.2f' % xy for xy in points))

def normal_cell_transform(i):
  assert 0 <= i < 40
  if 30 <= i <= 39:
    i -= 30
    angle = math.radians(36 * (i + 0.5))
    x = 20 * math.sin(angle)
    y = -20 * math.cos(angle)
    rotation = 180 + 36 * (i + 0.5)
  elif i % 3 == 0:
    i = i // 3
    angle = math.radians(36 * (i + 0.5))
    x = 50 * math.sin(angle) - 10 * math.cos(angle)
    y = -50 * math.cos(angle) - 10 * math.sin(angle)
    rotation = 180 + 36 * (i + 0.5)
  elif i % 3 == 1:
    i = i // 3
    angle = math.radians(36 * (i + 0.5))
    x = 40 * math.sin(angle)
    y = -40 * math.cos(angle)
    rotation = 36 * (i + 0.5)
  elif i % 3 == 2:
    i = i // 3
    angle = math.radians(36 * (i + 0.5))
    x = 50 * math.sin(angle) + 10 * math.cos(angle)
    y = -50 * math.cos(angle) + 10 * math.sin(angle)
    rotation = 180 + 36 * (i + 0.5)
  return 'translate(%.2f,%.2f) rotate(%d)' % (x, y, rotation)

def print_normal_svg(initial):
  print('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="-65 -65 130 130" style="background-color:#475e41;">')
  print(normal_board_svg())
  for i, piece in enumerate(initial):
    print(piece_svg(piece, normal_cell_transform(i)))
  print('</svg>')

def linear_board_svg():
  points=[(-63,7), (-63,-10), (500,-10), (500,7)]
  return '<polygon points="%s" style="fill:white;stroke:white;stroke-width:18;stroke-linejoin:round;"/>' % (' '.join('%.2f,%.2f' % xy for xy in points))

def linear_cell_transform(i):
  assert 0 <= i < 40
  if i == 29:
    x = 0
    rotation = 180
  elif 0 <= i <= 28:
    x = 13 + ((i // 3) * 3.3 + (i % 3)) * 13
    rotation = 0 if (i % 3 == 1) else 180
  else:
    i = 69 - i
    x = 425 + (i-30) * 15
    rotation = 180
  return 'translate(%.1f,%.1f) rotate(%d)' % (x - 60, -5 if rotation else 0, rotation)

def print_linear_svg(initial):
  print('<svg xmlns="http://www.w3.org/2000/svg" width="590" height="46" viewBox="-77 -25 590 46" style="background-color:#475e41;">')
  print(linear_board_svg())
  for i, piece in enumerate(initial):
    print(piece_svg(piece, linear_cell_transform(i)))
  print('</svg>')

if __name__ == '__main__':
  initial = 'c3 g1 b2 e3 f2 b1 c2 g2 e2 c2 f2 a2 d3 e1 a2 b3 c1 f3 e1 d1 c1 g1 d3 b1 c1 e3 a3 f3 g1 d1 e2 b1 c3 d2 b2 a1 e1 a1 g3 f1'.split()
  print_normal_svg(initial)
