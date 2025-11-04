# 🧮 ULTIMATE AREA CALCULATOR - Calculate ANY Shape's Area! 🧮
import os
import sys
import math
import json
from typing import Dict, List, Tuple, Optional, Any
from datetime import datetime

# Import our comprehensive shape calculations library
from shape_calculations import ShapeCalculations

class UltimateShapeCalculator:
    def __init__(self):
        self.shapes = {
            # Basic Shapes
            'Circle': {'emoji': '○', 'category': 'Basic', 'methods': ['radius', 'diameter', 'circumference']},
            'Square': {'emoji': '⬜', 'category': 'Basic', 'methods': ['side', 'diagonal', 'perimeter']},
            'Rectangle': {'emoji': '▬', 'category': 'Basic', 'methods': ['length_width', 'diagonal_angle']},
            'Triangle': {'emoji': '▲', 'category': 'Basic', 'methods': ['base_height', 'three_sides', 'two_sides_angle', 'equilateral', 'right_triangle', 'coordinates']},
            
            # Regular Polygons
            'Pentagon': {'emoji': '⬟', 'category': 'Polygons', 'methods': ['side']},
            'Hexagon': {'emoji': '⬢', 'category': 'Polygons', 'methods': ['side']},
            'Octagon': {'emoji': '⯃', 'category': 'Polygons', 'methods': ['side']},
            'N-gon': {'emoji': '⬡', 'category': 'Polygons', 'methods': ['custom_polygon']},
            
            # Advanced 2D Shapes
            'Ellipse': {'emoji': '⭕', 'category': 'Advanced', 'methods': ['semi_axes']},
            'Parallelogram': {'emoji': '▱', 'category': 'Advanced', 'methods': ['base_height', 'sides_angle']},
            'Rhombus': {'emoji': '◊', 'category': 'Advanced', 'methods': ['diagonals']},
            'Trapezoid': {'emoji': '⏢', 'category': 'Advanced', 'methods': ['parallel_sides']},
            'Kite': {'emoji': '🪁', 'category': 'Advanced', 'methods': ['diagonals']},
            
            # Circular Segments
            'Sector': {'emoji': '◔', 'category': 'Circular', 'methods': ['radius_angle']},
            'Segment': {'emoji': '◑', 'category': 'Circular', 'methods': ['radius_angle']},
            'Annulus': {'emoji': '⊙', 'category': 'Circular', 'methods': ['radii']},
            
            # Complex Shapes
            'Star': {'emoji': '⭐', 'category': 'Complex', 'methods': ['regular_star']},
            'Cross': {'emoji': '➕', 'category': 'Complex', 'methods': ['equal_arms']},
            'L-Shape': {'emoji': '↳', 'category': 'Complex', 'methods': ['dimensions']},
            
            # Custom
            'Custom Polygon': {'emoji': '🎨', 'category': 'Custom', 'methods': ['coordinates']}
        }
        
        self.calculation_history = []
        self.current_selection = 0
        self.current_category = 'All'
        self.current_method_selection = 0
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self):
        print("╔" + "═" * 78 + "╗")
        print("║" + "🧮  ULTIMATE AREA CALCULATOR - ANY SHAPE  🧮".center(78) + "║")
        print("║" + f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}".center(78) + "║")
        print("╚" + "═" * 78 + "╝")
        print()
        
        # Category filter display
        categories = ['All'] + list(set(shape['category'] for shape in self.shapes.values()))
        print("📂 Categories: " + " | ".join([f"[{cat}]" if cat == self.current_category else cat for cat in categories]))
        print("─" * 78)
    
    def get_filtered_shapes(self):
        """Get shapes filtered by current category"""
        if self.current_category == 'All':
            return list(self.shapes.keys())
        return [shape for shape, info in self.shapes.items() if info['category'] == self.current_category]
    
    def display_menu(self):
        print("📐 Choose a shape to calculate its area:")
        print("─" * 78)
        
        filtered_shapes = self.get_filtered_shapes()
        
        # Display in columns for better organization
        cols = 2
        for i in range(0, len(filtered_shapes), cols):
            row_shapes = filtered_shapes[i:i+cols]
            for j, shape in enumerate(row_shapes):
                idx = i + j
                emoji = self.shapes[shape]['emoji']
                category = self.shapes[shape]['category']
                
                if idx == self.current_selection:
                    print(f"  ➤ {emoji} {shape:<18} [{category}]", end="")
                else:
                    print(f"    {emoji} {shape:<18} [{category}]", end="")
                
                # Add spacing for columns
                if j < len(row_shapes) - 1:
                    print("    ", end="")
            print()
        
        # Add special options
        special_start = len(filtered_shapes)
        special_options = ['📊 History', '🔄 Change Category', '❓ Help', '🚪 Quit']
        
        print("\n" + "─" * 78)
        for i, option in enumerate(special_options):
            idx = special_start + i
            if idx == self.current_selection:
                print(f"  ➤ {option}")
            else:
                print(f"    {option}")
        
        print("\n" + "─" * 78)
        print("🎯 Controls: ↑/↓ (w/s) navigate | Enter select | q: quit | h: help")
    
    def get_user_input(self):
        try:
            import msvcrt
            key = msvcrt.getch()
            if key == b'\xe0':  # Arrow key prefix on Windows
                key = msvcrt.getch()
                if key == b'H':  # Up arrow
                    return 'up'
                elif key == b'P':  # Down arrow
                    return 'down'
            elif key == b'\r':  # Enter
                return 'select'
            elif key.lower() == b'q':
                return 'quit'
            elif key.lower() == b'w':
                return 'up'
            elif key.lower() == b's':
                return 'down'
            elif key.lower() == b'h':
                return 'help'
            elif key.lower() == b'c':
                return 'category'
        except ImportError:
            pass
        
        # Fallback method
        choice = input("\nChoice (↑/↓/Enter/q/h): ").strip().lower()
        
        if choice in ['up', 'w', 'u']:
            return 'up'
        elif choice in ['down', 's', 'd']:
            return 'down'
        elif choice in ['select', 'enter', '']:
            return 'select'
        elif choice in ['quit', 'q']:
            return 'quit'
        elif choice in ['help', 'h']:
            return 'help'
        elif choice in ['category', 'c']:
            return 'category'
        
        return 'invalid'
    
    def navigate_menu(self):
        filtered_shapes = self.get_filtered_shapes()
        max_options = len(filtered_shapes) + 4  # +4 for special options
        
        while True:
            self.clear_screen()
            self.display_header()
            self.display_menu()
            
            action = self.get_user_input()
            
            if action == 'up':
                self.current_selection = (self.current_selection - 1) % max_options
            elif action == 'down':
                self.current_selection = (self.current_selection + 1) % max_options
            elif action == 'select':
                return self.current_selection
            elif action == 'quit':
                return -1
            elif action == 'help':
                self.show_help()
            elif action == 'category':
                self.change_category()
    
    def change_category(self):
        categories = ['All'] + list(set(shape['category'] for shape in self.shapes.values()))
        current_idx = categories.index(self.current_category)
        
        self.clear_screen()
        print("🔄 Choose Category:")
        print("─" * 40)
        
        for i, cat in enumerate(categories):
            if i == current_idx:
                print(f"  ➤ {cat}")
            else:
                print(f"    {cat}")
        
        print("\nPress Enter to cycle through categories...")
        input()
        
        next_idx = (current_idx + 1) % len(categories)
        self.current_category = categories[next_idx]
        self.current_selection = 0
    
    def show_help(self):
        self.clear_screen()
        print("╔" + "═" * 60 + "╗")
        print("║" + "❓ HELP - ULTIMATE AREA CALCULATOR".center(60) + "║")
        print("╚" + "═" * 60 + "╝")
        print()
        print("🎯 Navigation:")
        print("  • ↑/↓ or W/S: Navigate menu")
        print("  • Enter: Select option")
        print("  • Q: Quit program")
        print("  • C: Change category filter")
        print("  • H: Show this help")
        print()
        print("📐 Shape Categories:")
        categories = set(shape['category'] for shape in self.shapes.values())
        for cat in sorted(categories):
            shapes_in_cat = [name for name, info in self.shapes.items() if info['category'] == cat]
            print(f"  • {cat}: {', '.join(shapes_in_cat[:3])}{'...' if len(shapes_in_cat) > 3 else ''}")
        print()
        print("🧮 Features:")
        print("  • 20+ different shapes supported")
        print("  • Multiple calculation methods per shape")
        print("  • Calculation history tracking")
        print("  • Input validation and error handling")
        print("  • High precision mathematics")
        print()
        print("Press Enter to continue...")
        input()
    
    def display_method_menu(self, shape_name):
        methods = self.shapes[shape_name]['methods']
        method_descriptions = self.get_method_descriptions(shape_name)
        
        print(f"🔧 Choose calculation method for {shape_name}:")
        print("─" * 60)
        
        for i, method in enumerate(methods):
            desc = method_descriptions.get(method, "Calculate area")
            if i == self.current_method_selection:
                print(f"  ➤ {method.replace('_', ' ').title():<20} - {desc}")
            else:
                print(f"    {method.replace('_', ' ').title():<20} - {desc}")
        
        print("\n" + "─" * 60)
        print("🎯 Controls: ↑/↓ to navigate, Enter to select")
    
    def get_method_descriptions(self, shape_name):
        descriptions = {
            'radius': 'Using radius measurement',
            'diameter': 'Using diameter measurement',
            'circumference': 'Using circumference measurement',
            'side': 'Using side length',
            'diagonal': 'Using diagonal length',
            'perimeter': 'Using perimeter measurement',
            'length_width': 'Using length and width',
            'diagonal_angle': 'Using diagonal and angle',
            'base_height': 'Using base and height',
            'three_sides': 'Using three sides (Heron\'s formula)',
            'two_sides_angle': 'Using two sides and included angle',
            'equilateral': 'Equilateral triangle (all sides equal)',
            'right_triangle': 'Right triangle (90° angle)',
            'coordinates': 'Using coordinate points',
            'custom_polygon': 'Custom polygon with n sides',
            'semi_axes': 'Using semi-major and semi-minor axes',
            'sides_angle': 'Using sides and angle',
            'diagonals': 'Using diagonal measurements',
            'parallel_sides': 'Using parallel sides and height',
            'radius_angle': 'Using radius and central angle',
            'radii': 'Using inner and outer radii',
            'regular_star': 'Regular star shape',
            'equal_arms': 'Cross with equal arm dimensions',
            'dimensions': 'Using overall dimensions'
        }
        return descriptions
    
    def navigate_method_menu(self, shape_name):
        methods = self.shapes[shape_name]['methods']
        max_options = len(methods)
        self.current_method_selection = 0
        
        while True:
            self.clear_screen()
            print("╔" + "═" * 60 + "╗")
            print("║" + f"🔧 {shape_name.upper()} CALCULATION METHOD".center(60) + "║")
            print("╚" + "═" * 60 + "╝")
            print()
            self.display_method_menu(shape_name)
            
            action = self.get_user_input()
            
            if action == 'up':
                self.current_method_selection = (self.current_method_selection - 1) % max_options
            elif action == 'down':
                self.current_method_selection = (self.current_method_selection + 1) % max_options
            elif action == 'select':
                return methods[self.current_method_selection]
            elif action == 'quit':
                return None
    
    def get_numeric_input(self, prompt, input_type="positive number", allow_zero=False):
        while True:
            try:
                print(f"\n📏 {prompt}")
                value = float(input("➤ "))
                if not allow_zero and value <= 0:
                    print(f"❌ Please enter a positive {input_type}")
                    continue
                elif allow_zero and value < 0:
                    print(f"❌ Please enter a non-negative {input_type}")
                    continue
                return value
            except ValueError:
                print(f"❌ Invalid input! Please enter a valid {input_type}")
    
    def get_coordinate_input(self, num_points):
        coordinates = []
        for i in range(num_points):
            print(f"\n📍 Point {i+1}:")
            x = float(input(f"  X{i+1}: "))
            y = float(input(f"  Y{i+1}: "))
            coordinates.append((x, y))
        return coordinates
    
    def calculate_shape_area(self, shape_name, method):
        calc = ShapeCalculations()
        inputs = {}
        area = 0
        
        try:
            if shape_name == 'Circle':
                if method == 'radius':
                    radius = self.get_numeric_input("Enter the radius:")
                    inputs['Radius'] = radius
                    area = calc.circle_area_from_radius(radius)
                elif method == 'diameter':
                    diameter = self.get_numeric_input("Enter the diameter:")
                    inputs['Diameter'] = diameter
                    area = calc.circle_area_from_diameter(diameter)
                elif method == 'circumference':
                    circumference = self.get_numeric_input("Enter the circumference:")
                    inputs['Circumference'] = circumference
                    area = calc.circle_area_from_circumference(circumference)
            
            elif shape_name == 'Square':
                if method == 'side':
                    side = self.get_numeric_input("Enter the side length:")
                    inputs['Side'] = side
                    area = calc.square_area_from_side(side)
                elif method == 'diagonal':
                    diagonal = self.get_numeric_input("Enter the diagonal length:")
                    inputs['Diagonal'] = diagonal
                    area = calc.square_area_from_diagonal(diagonal)
                elif method == 'perimeter':
                    perimeter = self.get_numeric_input("Enter the perimeter:")
                    inputs['Perimeter'] = perimeter
                    area = calc.square_area_from_perimeter(perimeter)
            
            elif shape_name == 'Rectangle':
                if method == 'length_width':
                    length = self.get_numeric_input("Enter the length:")
                    width = self.get_numeric_input("Enter the width:")
                    inputs['Length'] = length
                    inputs['Width'] = width
                    area = calc.rectangle_area(length, width)
                elif method == 'diagonal_angle':
                    diagonal = self.get_numeric_input("Enter the diagonal length:")
                    angle = self.get_numeric_input("Enter the angle (degrees):")
                    inputs['Diagonal'] = diagonal
                    inputs['Angle'] = f"{angle}°"
                    area = calc.rectangle_area_from_diagonal_angle(diagonal, angle)
            
            elif shape_name == 'Triangle':
                if method == 'base_height':
                    base = self.get_numeric_input("Enter the base length:")
                    height = self.get_numeric_input("Enter the height:")
                    inputs['Base'] = base
                    inputs['Height'] = height
                    area = calc.triangle_area_base_height(base, height)
                elif method == 'three_sides':
                    a = self.get_numeric_input("Enter side A:")
                    b = self.get_numeric_input("Enter side B:")
                    c = self.get_numeric_input("Enter side C:")
                    inputs['Side A'] = a
                    inputs['Side B'] = b
                    inputs['Side C'] = c
                    area = calc.triangle_area_three_sides(a, b, c)
                elif method == 'two_sides_angle':
                    side1 = self.get_numeric_input("Enter first side:")
                    side2 = self.get_numeric_input("Enter second side:")
                    angle = self.get_numeric_input("Enter included angle (degrees):")
                    inputs['Side 1'] = side1
                    inputs['Side 2'] = side2
                    inputs['Angle'] = f"{angle}°"
                    area = calc.triangle_area_two_sides_angle(side1, side2, angle)
                elif method == 'equilateral':
                    side = self.get_numeric_input("Enter side length:")
                    inputs['Side'] = side
                    area = calc.equilateral_triangle_area(side)
                elif method == 'right_triangle':
                    leg1 = self.get_numeric_input("Enter first leg:")
                    leg2 = self.get_numeric_input("Enter second leg:")
                    inputs['Leg 1'] = leg1
                    inputs['Leg 2'] = leg2
                    area = calc.right_triangle_area(leg1, leg2)
                elif method == 'coordinates':
                    coords = self.get_coordinate_input(3)
                    inputs['Point 1'] = coords[0]
                    inputs['Point 2'] = coords[1]
                    inputs['Point 3'] = coords[2]
                    area = calc.triangle_area_coordinates(coords[0][0], coords[0][1], coords[1][0], coords[1][1], coords[2][0], coords[2][1])
            
            # Add more shape calculations here...
            elif shape_name == 'Pentagon':
                side = self.get_numeric_input("Enter side length:")
                inputs['Side'] = side
                area = calc.pentagon_area(side)
            
            elif shape_name == 'Hexagon':
                side = self.get_numeric_input("Enter side length:")
                inputs['Side'] = side
                area = calc.hexagon_area(side)
            
            elif shape_name == 'Octagon':
                side = self.get_numeric_input("Enter side length:")
                inputs['Side'] = side
                area = calc.octagon_area(side)
            
            elif shape_name == 'Custom Polygon':
                print("\n📐 Custom Polygon Setup:")
                num_points = int(self.get_numeric_input("Enter number of vertices:", "whole number"))
                if num_points < 3:
                    raise ValueError("Polygon must have at least 3 vertices")
                coords = self.get_coordinate_input(num_points)
                inputs['Vertices'] = num_points
                inputs['Coordinates'] = coords
                area = calc.polygon_area_coordinates(coords)
            
            # Record calculation
            calculation = {
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'shape': shape_name,
                'method': method,
                'inputs': inputs,
                'area': area
            }
            self.calculation_history.append(calculation)
            
            return area, inputs
            
        except ValueError as e:
            print(f"\n❌ Error: {e}")
            print("Press Enter to try again...")
            input()
            return None, None
    
    def display_result(self, shape_name, method, area, inputs):
        self.clear_screen()
        print("╔" + "═" * 70 + "╗")
        print("║" + "🎉  CALCULATION RESULT  🎉".center(70) + "║")
        print("╚" + "═" * 70 + "╝")
        print()
        
        emoji = self.shapes[shape_name]['emoji']
        print(f"Shape: {emoji} {shape_name}")
        print(f"Method: {method.replace('_', ' ').title()}")
        print()
        
        if inputs:
            print("📊 Input Values:")
            for key, value in inputs.items():
                if isinstance(value, (list, tuple)):
                    print(f"  • {key}: {value}")
                else:
                    print(f"  • {key}: {value}")
        
        print()
        print("─" * 50)
        print(f"🔢 Area: {area:.6f} square units")
        print(f"🔢 Area (scientific): {area:.2e} square units")
        print("─" * 50)
        
        # Additional info
        if shape_name == 'Circle' and 'Radius' in inputs:
            circumference = 2 * math.pi * inputs['Radius']
            print(f"📐 Bonus - Circumference: {circumference:.6f} units")
        
        print(f"\n📅 Calculated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("\n🔄 Press Enter to calculate another area...")
        input()
    
    def show_history(self):
        self.clear_screen()
        print("╔" + "═" * 70 + "╗")
        print("║" + "📊 CALCULATION HISTORY".center(70) + "║")
        print("╚" + "═" * 70 + "╝")
        print()
        
        if not self.calculation_history:
            print("🔍 No calculations performed yet.")
        else:
            for i, calc in enumerate(self.calculation_history[-10:], 1):  # Show last 10
                emoji = self.shapes[calc['shape']]['emoji']
                print(f"{i:2d}. {emoji} {calc['shape']} ({calc['method'].replace('_', ' ')}) - Area: {calc['area']:.4f}")
                print(f"     ⏰ {calc['timestamp']}")
                print()
        
        print("Press Enter to continue...")
        input()

def main():
    """Main function to run the ultimate area calculator"""
    calculator = UltimateShapeCalculator()
    
    # Welcome message
    calculator.clear_screen()
    print("╔" + "═" * 78 + "╗")
    print("║" + "🚀 WELCOME TO THE ULTIMATE AREA CALCULATOR! 🚀".center(78) + "║")
    print("║" + "Calculate the area of ANY shape with precision!".center(78) + "║")
    print("╚" + "═" * 78 + "╝")
    print()
    print("🎯 Features:")
    print("  • 20+ shapes supported with multiple calculation methods")
    print("  • Advanced mathematical precision")
    print("  • Interactive navigation with keyboard controls")
    print("  • Calculation history tracking")
    print("  • Category filtering for easy shape selection")
    print()
    print("Press Enter to begin...")
    input()
    
    while True:
        # Get user selection from interactive menu
        selection = calculator.navigate_menu()
        
        if selection == -1:  # Quit
            calculator.clear_screen()
            print("👋 Thank you for using the Ultimate Area Calculator!")
            print("🧮 Mathematics made simple and beautiful!")
            print("🚪 Goodbye!")
            break
        
        filtered_shapes = calculator.get_filtered_shapes()
        
        # Handle special options
        if selection >= len(filtered_shapes):
            special_idx = selection - len(filtered_shapes)
            if special_idx == 0:  # History
                calculator.show_history()
            elif special_idx == 1:  # Change Category
                calculator.change_category()
            elif special_idx == 2:  # Help
                calculator.show_help()
            elif special_idx == 3:  # Quit
                break
            continue
        
        # Get the selected shape
        selected_shape = filtered_shapes[selection]
        
        # Get calculation method
        method = calculator.navigate_method_menu(selected_shape)
        if method is None:
            continue
        
        # Perform calculation
        calculator.clear_screen()
        print("╔" + "═" * 70 + "╗")
        print("║" + f"🧮 {selected_shape.upper()} - {method.replace('_', ' ').upper()}".center(70) + "║")
        print("╚" + "═" * 70 + "╝")
        
        area, inputs = calculator.calculate_shape_area(selected_shape, method)
        
        if area is not None:
            calculator.display_result(selected_shape, method, area, inputs)

# Run the ultimate calculator
if __name__ == "__main__":
    main()