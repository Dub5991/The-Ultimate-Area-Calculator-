# ═══════════════════════════════════════════════════════════════════════════════
# 🧮 SHAPE CALCULATIONS LIBRARY - Mathematical Functions for ANY Shape! 🧮
# ═══════════════════════════════════════════════════════════════════════════════
"""
Advanced mathematical calculations library for geometric shapes.
Supports 20+ different shapes with multiple calculation methods each.

Author: Ultimate Area Calculator Team
Version: 1.0.0
License: MIT
"""

import math
from typing import List, Tuple


class BasicShapes:
    """Calculations for fundamental geometric shapes"""
    
    @staticmethod
    def circle_area_from_radius(radius: float) -> float:
        """
        Calculate circle area from radius
        Formula: π × r²
        
        Args:
            radius (float): Circle radius
            
        Returns:
            float: Area in square units
        """
        return math.pi * radius ** 2
    
    @staticmethod
    def circle_area_from_diameter(diameter: float) -> float:
        """
        Calculate circle area from diameter
        Formula: π × (d/2)²
        
        Args:
            diameter (float): Circle diameter
            
        Returns:
            float: Area in square units
        """
        return math.pi * (diameter / 2) ** 2
    
    @staticmethod
    def circle_area_from_circumference(circumference: float) -> float:
        """
        Calculate circle area from circumference
        Formula: π × (C/2π)²
        
        Args:
            circumference (float): Circle circumference
            
        Returns:
            float: Area in square units
        """
        radius = circumference / (2 * math.pi)
        return math.pi * radius ** 2
    
    @staticmethod
    def square_area_from_side(side: float) -> float:
        """
        Calculate square area from side length
        Formula: s²
        
        Args:
            side (float): Side length
            
        Returns:
            float: Area in square units
        """
        return side ** 2
    
    @staticmethod
    def square_area_from_diagonal(diagonal: float) -> float:
        """
        Calculate square area from diagonal
        Formula: d²/2
        
        Args:
            diagonal (float): Diagonal length
            
        Returns:
            float: Area in square units
        """
        side = diagonal / math.sqrt(2)
        return side ** 2
    
    @staticmethod
    def square_area_from_perimeter(perimeter: float) -> float:
        """
        Calculate square area from perimeter
        Formula: (P/4)²
        
        Args:
            perimeter (float): Perimeter length
            
        Returns:
            float: Area in square units
        """
        side = perimeter / 4
        return side ** 2
    
    @staticmethod
    def rectangle_area(length: float, width: float) -> float:
        """
        Calculate rectangle area from length and width
        Formula: l × w
        
        Args:
            length (float): Rectangle length
            width (float): Rectangle width
            
        Returns:
            float: Area in square units
        """
        return length * width
    
    @staticmethod
    def rectangle_area_from_diagonal_angle(diagonal: float, angle_degrees: float) -> float:
        """
        Calculate rectangle area from diagonal and angle
        Formula: d² × sin(2θ) / 2
        
        Args:
            diagonal (float): Diagonal length
            angle_degrees (float): Angle between diagonal and side in degrees
            
        Returns:
            float: Area in square units
        """
        angle_rad = math.radians(angle_degrees)
        return (diagonal ** 2 * math.sin(2 * angle_rad)) / 2


class TriangleCalculations:
    """Advanced triangle area calculations using various methods"""
    
    @staticmethod
    def triangle_area_base_height(base: float, height: float) -> float:
        """
        Calculate triangle area using base and height
        Formula: ½ × b × h
        
        Args:
            base (float): Triangle base
            height (float): Triangle height (perpendicular to base)
            
        Returns:
            float: Area in square units
        """
        return 0.5 * base * height
    
    @staticmethod
    def triangle_area_three_sides(a: float, b: float, c: float) -> float:
        """
        Calculate triangle area using Heron's formula
        Formula: √[s(s-a)(s-b)(s-c)] where s = (a+b+c)/2
        
        Args:
            a (float): First side length
            b (float): Second side length
            c (float): Third side length
            
        Returns:
            float: Area in square units
            
        Raises:
            ValueError: If sides don't form a valid triangle
        """
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Invalid triangle: sides don't satisfy triangle inequality")
        s = (a + b + c) / 2  # semi-perimeter
        return math.sqrt(s * (s - a) * (s - b) * (s - c))
    
    @staticmethod
    def triangle_area_two_sides_angle(side1: float, side2: float, angle_degrees: float) -> float:
        """
        Calculate triangle area using SAS (Side-Angle-Side) formula
        Formula: ½ × a × b × sin(C)
        
        Args:
            side1 (float): First side length
            side2 (float): Second side length
            angle_degrees (float): Included angle in degrees
            
        Returns:
            float: Area in square units
        """
        angle_rad = math.radians(angle_degrees)
        return 0.5 * side1 * side2 * math.sin(angle_rad)
    
    @staticmethod
    def triangle_area_coordinates(x1: float, y1: float, x2: float, y2: float, x3: float, y3: float) -> float:
        """
        Calculate triangle area from coordinate points using cross product
        Formula: ½ × |x1(y2-y3) + x2(y3-y1) + x3(y1-y2)|
        
        Args:
            x1, y1 (float): First vertex coordinates
            x2, y2 (float): Second vertex coordinates
            x3, y3 (float): Third vertex coordinates
            
        Returns:
            float: Area in square units
        """
        return abs((x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)) / 2)
    
    @staticmethod
    def equilateral_triangle_area(side: float) -> float:
        """
        Calculate equilateral triangle area
        Formula: (√3/4) × s²
        
        Args:
            side (float): Side length
            
        Returns:
            float: Area in square units
        """
        return (math.sqrt(3) / 4) * side ** 2
    
    @staticmethod
    def right_triangle_area(leg1: float, leg2: float) -> float:
        """
        Calculate right triangle area from two legs
        Formula: ½ × leg1 × leg2
        
        Args:
            leg1 (float): First leg length
            leg2 (float): Second leg length
            
        Returns:
            float: Area in square units
        """
        return 0.5 * leg1 * leg2


class RegularPolygons:
    """Calculations for regular polygons (equal sides and angles)"""
    
    @staticmethod
    def regular_polygon_area_from_side(n: int, side: float) -> float:
        """
        Calculate regular polygon area from number of sides and side length
        Formula: ½ × perimeter × apothem
        
        Args:
            n (int): Number of sides
            side (float): Side length
            
        Returns:
            float: Area in square units
        """
        apothem = side / (2 * math.tan(math.pi / n))
        perimeter = n * side
        return 0.5 * perimeter * apothem
    
    @staticmethod
    def pentagon_area(side: float) -> float:
        """
        Calculate regular pentagon area
        Formula: ¼ × √(25 + 10√5) × s²
        
        Args:
            side (float): Side length
            
        Returns:
            float: Area in square units
        """
        return RegularPolygons.regular_polygon_area_from_side(5, side)
    
    @staticmethod
    def hexagon_area(side: float) -> float:
        """
        Calculate regular hexagon area
        Formula: (3√3/2) × s²
        
        Args:
            side (float): Side length
            
        Returns:
            float: Area in square units
        """
        return (3 * math.sqrt(3) / 2) * side ** 2
    
    @staticmethod
    def octagon_area(side: float) -> float:
        """
        Calculate regular octagon area
        Formula: 2(1 + √2) × s²
        
        Args:
            side (float): Side length
            
        Returns:
            float: Area in square units
        """
        return 2 * (1 + math.sqrt(2)) * side ** 2
    
    @staticmethod
    def n_gon_area(n: int, side: float) -> float:
        """
        Calculate n-sided regular polygon area
        
        Args:
            n (int): Number of sides (must be >= 3)
            side (float): Side length
            
        Returns:
            float: Area in square units
            
        Raises:
            ValueError: If n < 3
        """
        if n < 3:
            raise ValueError("Polygon must have at least 3 sides")
        return RegularPolygons.regular_polygon_area_from_side(n, side)


class AdvancedShapes:
    """Calculations for advanced 2D geometric shapes"""
    
    @staticmethod
    def ellipse_area(semi_major: float, semi_minor: float) -> float:
        """
        Calculate ellipse area from semi-major and semi-minor axes
        Formula: π × a × b
        
        Args:
            semi_major (float): Semi-major axis length
            semi_minor (float): Semi-minor axis length
            
        Returns:
            float: Area in square units
        """
        return math.pi * semi_major * semi_minor
    
    @staticmethod
    def parallelogram_area(base: float, height: float) -> float:
        """
        Calculate parallelogram area from base and height
        Formula: b × h
        
        Args:
            base (float): Base length
            height (float): Height (perpendicular distance between parallel sides)
            
        Returns:
            float: Area in square units
        """
        return base * height
    
    @staticmethod
    def parallelogram_area_sides_angle(side1: float, side2: float, angle_degrees: float) -> float:
        """
        Calculate parallelogram area from sides and included angle
        Formula: a × b × sin(θ)
        
        Args:
            side1 (float): First side length
            side2 (float): Adjacent side length
            angle_degrees (float): Included angle in degrees
            
        Returns:
            float: Area in square units
        """
        angle_rad = math.radians(angle_degrees)
        return side1 * side2 * math.sin(angle_rad)
    
    @staticmethod
    def rhombus_area_diagonals(d1: float, d2: float) -> float:
        """
        Calculate rhombus area from diagonals
        Formula: (d1 × d2) / 2
        
        Args:
            d1 (float): First diagonal length
            d2 (float): Second diagonal length
            
        Returns:
            float: Area in square units
        """
        return (d1 * d2) / 2
    
    @staticmethod
    def trapezoid_area(base1: float, base2: float, height: float) -> float:
        """
        Calculate trapezoid area from parallel sides and height
        Formula: ½ × (b1 + b2) × h
        
        Args:
            base1 (float): First parallel side length
            base2 (float): Second parallel side length
            height (float): Height (perpendicular distance between parallel sides)
            
        Returns:
            float: Area in square units
        """
        return ((base1 + base2) * height) / 2
    
    @staticmethod
    def kite_area(d1: float, d2: float) -> float:
        """
        Calculate kite area from diagonals
        Formula: (d1 × d2) / 2
        
        Args:
            d1 (float): First diagonal length
            d2 (float): Second diagonal length
            
        Returns:
            float: Area in square units
        """
        return (d1 * d2) / 2


class CircularShapes:
    """Calculations for circular segments and related shapes"""
    
    @staticmethod
    def sector_area(radius: float, angle_degrees: float) -> float:
        """
        Calculate circular sector area
        Formula: ½ × r² × θ (where θ is in radians)
        
        Args:
            radius (float): Circle radius
            angle_degrees (float): Central angle in degrees
            
        Returns:
            float: Area in square units
        """
        angle_rad = math.radians(angle_degrees)
        return 0.5 * radius ** 2 * angle_rad
    
    @staticmethod
    def segment_area(radius: float, angle_degrees: float) -> float:
        """
        Calculate circular segment area
        Formula: ½ × r² × (θ - sin(θ))
        
        Args:
            radius (float): Circle radius
            angle_degrees (float): Central angle in degrees
            
        Returns:
            float: Area in square units
        """
        angle_rad = math.radians(angle_degrees)
        sector_area = 0.5 * radius ** 2 * angle_rad
        triangle_area = 0.5 * radius ** 2 * math.sin(angle_rad)
        return sector_area - triangle_area
    
    @staticmethod
    def annulus_area(outer_radius: float, inner_radius: float) -> float:
        """
        Calculate annulus (ring) area
        Formula: π × (R² - r²)
        
        Args:
            outer_radius (float): Outer circle radius
            inner_radius (float): Inner circle radius
            
        Returns:
            float: Area in square units
        """
        return math.pi * (outer_radius ** 2 - inner_radius ** 2)


class ComplexShapes:
    """Calculations for complex and composite shapes"""
    
    @staticmethod
    def star_area_regular(outer_radius: float, inner_radius: float, points: int) -> float:
        """
        Calculate regular star area
        Formula: n × ½ × R × r × sin(π/n)
        
        Args:
            outer_radius (float): Radius to star points
            inner_radius (float): Radius to inner vertices
            points (int): Number of star points
            
        Returns:
            float: Area in square units
        """
        outer_angle = 2 * math.pi / points
        triangle_area = 0.5 * outer_radius * inner_radius * math.sin(outer_angle / 2)
        return points * triangle_area
    
    @staticmethod
    def cross_area_equal_arms(arm_length: float, arm_width: float) -> float:
        """
        Calculate cross area with equal arms
        Formula: 2 × l × w - w²
        
        Args:
            arm_length (float): Length of each arm
            arm_width (float): Width of each arm
            
        Returns:
            float: Area in square units
        """
        return arm_length * arm_width * 2 - arm_width ** 2
    
    @staticmethod
    def l_shape_area(total_length: float, total_width: float, cut_length: float, cut_width: float) -> float:
        """
        Calculate L-shape area by subtraction
        Formula: (total area) - (cut-out area)
        
        Args:
            total_length (float): Total bounding rectangle length
            total_width (float): Total bounding rectangle width
            cut_length (float): Cut-out rectangle length
            cut_width (float): Cut-out rectangle width
            
        Returns:
            float: Area in square units
        """
        total_area = total_length * total_width
        cut_area = cut_length * cut_width
        return total_area - cut_area
    
    @staticmethod
    def t_shape_area(horizontal_length: float, horizontal_width: float, 
                     vertical_length: float, vertical_width: float) -> float:
        """
        Calculate T-shape area
        Formula: (horizontal area) + (vertical area) - (overlap area)
        
        Args:
            horizontal_length (float): Horizontal bar length
            horizontal_width (float): Horizontal bar width
            vertical_length (float): Vertical bar length
            vertical_width (float): Vertical bar width
            
        Returns:
            float: Area in square units
        """
        horizontal_area = horizontal_length * horizontal_width
        vertical_area = vertical_length * vertical_width
        overlap_area = min(horizontal_width, vertical_length) * min(horizontal_length, vertical_width)
        return horizontal_area + vertical_area - overlap_area


class CustomShapes:
    """Calculations for custom and user-defined shapes"""
    
    @staticmethod
    def polygon_area_coordinates(coordinates: List[Tuple[float, float]]) -> float:
        """
        Calculate polygon area using shoelace formula
        Formula: ½ × |Σ(xi × yi+1 - xi+1 × yi)|
        
        Args:
            coordinates (List[Tuple[float, float]]): List of (x, y) coordinate pairs
            
        Returns:
            float: Area in square units
            
        Raises:
            ValueError: If less than 3 coordinates provided
        """
        n = len(coordinates)
        if n < 3:
            raise ValueError("Need at least 3 coordinates for a polygon")
        
        area = 0
        for i in range(n):
            j = (i + 1) % n
            area += coordinates[i][0] * coordinates[j][1]
            area -= coordinates[j][0] * coordinates[i][1]
        
        return abs(area) / 2
    
    @staticmethod
    def monte_carlo_area_estimate(coordinates: List[Tuple[float, float]], num_samples: int = 10000) -> float:
        """
        Estimate polygon area using Monte Carlo method
        Useful for very complex or irregular shapes
        
        Args:
            coordinates (List[Tuple[float, float]]): List of polygon vertices
            num_samples (int): Number of random samples for estimation
            
        Returns:
            float: Estimated area in square units
        """
        import random
        
        # Find bounding rectangle
        x_coords = [coord[0] for coord in coordinates]
        y_coords = [coord[1] for coord in coordinates]
        min_x, max_x = min(x_coords), max(x_coords)
        min_y, max_y = min(y_coords), max(y_coords)
        
        # Bounding rectangle area
        rect_area = (max_x - min_x) * (max_y - min_y)
        
        # Count points inside polygon
        inside_count = 0
        for _ in range(num_samples):
            x = random.uniform(min_x, max_x)
            y = random.uniform(min_y, max_y)
            
            if CustomShapes._point_in_polygon(x, y, coordinates):
                inside_count += 1
        
        return rect_area * (inside_count / num_samples)
    
    @staticmethod
    def _point_in_polygon(x: float, y: float, coordinates: List[Tuple[float, float]]) -> bool:
        """
        Check if point is inside polygon using ray casting algorithm
        
        Args:
            x, y (float): Point coordinates
            coordinates (List[Tuple[float, float]]): Polygon vertices
            
        Returns:
            bool: True if point is inside polygon
        """
        n = len(coordinates)
        inside = False
        
        p1x, p1y = coordinates[0]
        for i in range(1, n + 1):
            p2x, p2y = coordinates[i % n]
            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    if x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xinters:
                            inside = not inside
            p1x, p1y = p2x, p2y
        
        return inside


# Main calculation class that combines all shape types
class ShapeCalculations:
    """
    Unified interface for all shape calculations
    Combines all shape calculation classes into one convenient interface
    """
    
    def __init__(self):
        self.basic = BasicShapes()
        self.triangles = TriangleCalculations()
        self.polygons = RegularPolygons()
        self.advanced = AdvancedShapes()
        self.circular = CircularShapes()
        self.complex = ComplexShapes()
        self.custom = CustomShapes()
    
    # Basic shapes
    def circle_area_from_radius(self, radius: float) -> float:
        return self.basic.circle_area_from_radius(radius)
    
    def circle_area_from_diameter(self, diameter: float) -> float:
        return self.basic.circle_area_from_diameter(diameter)
    
    def circle_area_from_circumference(self, circumference: float) -> float:
        return self.basic.circle_area_from_circumference(circumference)
    
    def square_area_from_side(self, side: float) -> float:
        return self.basic.square_area_from_side(side)
    
    def square_area_from_diagonal(self, diagonal: float) -> float:
        return self.basic.square_area_from_diagonal(diagonal)
    
    def square_area_from_perimeter(self, perimeter: float) -> float:
        return self.basic.square_area_from_perimeter(perimeter)
    
    def rectangle_area(self, length: float, width: float) -> float:
        return self.basic.rectangle_area(length, width)
    
    def rectangle_area_from_diagonal_angle(self, diagonal: float, angle_degrees: float) -> float:
        return self.basic.rectangle_area_from_diagonal_angle(diagonal, angle_degrees)
    
    # Triangle calculations
    def triangle_area_base_height(self, base: float, height: float) -> float:
        return self.triangles.triangle_area_base_height(base, height)
    
    def triangle_area_three_sides(self, a: float, b: float, c: float) -> float:
        return self.triangles.triangle_area_three_sides(a, b, c)
    
    def triangle_area_two_sides_angle(self, side1: float, side2: float, angle_degrees: float) -> float:
        return self.triangles.triangle_area_two_sides_angle(side1, side2, angle_degrees)
    
    def triangle_area_coordinates(self, x1: float, y1: float, x2: float, y2: float, x3: float, y3: float) -> float:
        return self.triangles.triangle_area_coordinates(x1, y1, x2, y2, x3, y3)
    
    def equilateral_triangle_area(self, side: float) -> float:
        return self.triangles.equilateral_triangle_area(side)
    
    def right_triangle_area(self, leg1: float, leg2: float) -> float:
        return self.triangles.right_triangle_area(leg1, leg2)
    
    # Regular polygons
    def pentagon_area(self, side: float) -> float:
        return self.polygons.pentagon_area(side)
    
    def hexagon_area(self, side: float) -> float:
        return self.polygons.hexagon_area(side)
    
    def octagon_area(self, side: float) -> float:
        return self.polygons.octagon_area(side)
    
    def n_gon_area(self, n: int, side: float) -> float:
        return self.polygons.n_gon_area(n, side)
    
    # Advanced shapes
    def ellipse_area(self, semi_major: float, semi_minor: float) -> float:
        return self.advanced.ellipse_area(semi_major, semi_minor)
    
    def parallelogram_area(self, base: float, height: float) -> float:
        return self.advanced.parallelogram_area(base, height)
    
    def parallelogram_area_sides_angle(self, side1: float, side2: float, angle_degrees: float) -> float:
        return self.advanced.parallelogram_area_sides_angle(side1, side2, angle_degrees)
    
    def rhombus_area_diagonals(self, d1: float, d2: float) -> float:
        return self.advanced.rhombus_area_diagonals(d1, d2)
    
    def trapezoid_area(self, base1: float, base2: float, height: float) -> float:
        return self.advanced.trapezoid_area(base1, base2, height)
    
    def kite_area(self, d1: float, d2: float) -> float:
        return self.advanced.kite_area(d1, d2)
    
    # Circular shapes
    def sector_area(self, radius: float, angle_degrees: float) -> float:
        return self.circular.sector_area(radius, angle_degrees)
    
    def segment_area(self, radius: float, angle_degrees: float) -> float:
        return self.circular.segment_area(radius, angle_degrees)
    
    def annulus_area(self, outer_radius: float, inner_radius: float) -> float:
        return self.circular.annulus_area(outer_radius, inner_radius)
    
    # Complex shapes
    def star_area_regular(self, outer_radius: float, inner_radius: float, points: int) -> float:
        return self.complex.star_area_regular(outer_radius, inner_radius, points)
    
    def cross_area_equal_arms(self, arm_length: float, arm_width: float) -> float:
        return self.complex.cross_area_equal_arms(arm_length, arm_width)
    
    def l_shape_area(self, total_length: float, total_width: float, cut_length: float, cut_width: float) -> float:
        return self.complex.l_shape_area(total_length, total_width, cut_length, cut_width)
    
    def t_shape_area(self, horizontal_length: float, horizontal_width: float, 
                     vertical_length: float, vertical_width: float) -> float:
        return self.complex.t_shape_area(horizontal_length, horizontal_width, vertical_length, vertical_width)
    
    # Custom shapes
    def polygon_area_coordinates(self, coordinates: List[Tuple[float, float]]) -> float:
        return self.custom.polygon_area_coordinates(coordinates)
    
    def monte_carlo_area_estimate(self, coordinates: List[Tuple[float, float]], num_samples: int = 10000) -> float:
        return self.custom.monte_carlo_area_estimate(coordinates, num_samples)


# Convenience functions for backwards compatibility
def calculate_square_area(side: float) -> float:
    """Legacy function for square area calculation"""
    return BasicShapes.square_area_from_side(side)

def calculate_rectangle_area(length: float, width: float) -> float:
    """Legacy function for rectangle area calculation"""
    return BasicShapes.rectangle_area(length, width)

def calculate_circle_area(radius: float) -> float:
    """Legacy function for circle area calculation"""
    return BasicShapes.circle_area_from_radius(radius)

def calculate_triangle_area_base_height(base: float, height: float) -> float:
    """Legacy function for triangle area calculation"""
    return TriangleCalculations.triangle_area_base_height(base, height)

def calculate_triangle_area_three_sides(a: float, b: float, c: float) -> float:
    """Legacy function for triangle area calculation using Heron's formula"""
    return TriangleCalculations.triangle_area_three_sides(a, b, c)

def calculate_triangle_area_two_sides_angle(side1: float, side2: float, angle_degrees: float) -> float:
    """Legacy function for triangle area calculation using SAS"""
    return TriangleCalculations.triangle_area_two_sides_angle(side1, side2, angle_degrees)

def calculate_equilateral_triangle_area(side: float) -> float:
    """Legacy function for equilateral triangle area calculation"""
    return TriangleCalculations.equilateral_triangle_area(side)


# Module metadata
__version__ = "1.0.0"
__author__ = "Ultimate Area Calculator Team"
__license__ = "MIT"
__description__ = "Advanced mathematical calculations library for geometric shapes"