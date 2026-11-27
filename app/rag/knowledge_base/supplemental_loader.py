"""Supplemental content loader for educational RAG knowledge base."""

import json
from pathlib import Path
from typing import List
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.rag.services.ingestion import DocumentIngestionService
from app.rag.utils.text_processing import clean_text, split_by_headings
from app.models.topic import Topic


class SupplementalLoader:
    """Loader for supplemental educational content (explanations, examples, practice problems)."""

    def __init__(self, db: AsyncSession, supplemental_base_path: str | None = None):
        self.db = db
        self.ingestion_service = DocumentIngestionService(db)
        self.supplemental_base_path = Path(supplemental_base_path) if supplemental_base_path else Path("data/supplemental")

    async def load_mathematics_supplemental(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        language: str = "en",
    ) -> List[UUID]:
        """Load supplemental content for Class 8 Mathematics."""
        document_ids = []

        supplemental_content = self._get_math_supplemental_content()

        for item in supplemental_content:
            topic = await self._get_or_create_topic(subject_id, item["topic"])

            document = await self.ingestion_service.ingest_from_text(
                tutor_id=tutor_id,
                subject_id=subject_id,
                topic_id=topic.id if topic else None,
                title=item["title"],
                content=item["content"],
                source_type="supplemental",
                source_path=item.get("source_path"),
                language=language,
                document_metadata={
                    "category": item["category"],
                    "topic": item["topic"],
                    "subject": "Mathematics",
                    "grade": "8",
                    "board": "CBSE",
                    "difficulty": item.get("difficulty", "medium"),
                },
            )
            document_ids.append(document.id)

        return document_ids

    async def load_science_supplemental(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        language: str = "en",
    ) -> List[UUID]:
        """Load supplemental content for Class 8 Science."""
        document_ids = []

        supplemental_content = self._get_science_supplemental_content()

        for item in supplemental_content:
            topic = await self._get_or_create_topic(subject_id, item["topic"])

            document = await self.ingestion_service.ingest_from_text(
                tutor_id=tutor_id,
                subject_id=subject_id,
                topic_id=topic.id if topic else None,
                title=item["title"],
                content=item["content"],
                source_type="supplemental",
                source_path=item.get("source_path"),
                language=language,
                document_metadata={
                    "category": item["category"],
                    "topic": item["topic"],
                    "subject": "Science",
                    "grade": "8",
                    "board": "CBSE",
                    "difficulty": item.get("difficulty", "medium"),
                },
            )
            document_ids.append(document.id)

        return document_ids

    async def load_english_supplemental(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        language: str = "en",
    ) -> List[UUID]:
        """Load supplemental content for Class 8 English."""
        document_ids = []

        supplemental_content = self._get_english_supplemental_content()

        for item in supplemental_content:
            topic = await self._get_or_create_topic(subject_id, item["topic"])

            document = await self.ingestion_service.ingest_from_text(
                tutor_id=tutor_id,
                subject_id=subject_id,
                topic_id=topic.id if topic else None,
                title=item["title"],
                content=item["content"],
                source_type="supplemental",
                source_path=item.get("source_path"),
                language=language,
                document_metadata={
                    "category": item["category"],
                    "topic": item["topic"],
                    "subject": "English",
                    "grade": "8",
                    "board": "CBSE",
                    "difficulty": item.get("difficulty", "medium"),
                },
            )
            document_ids.append(document.id)

        return document_ids

    def _get_math_supplemental_content(self) -> List[dict]:
        """Get supplemental mathematics content."""
        return [
            {
                "title": "Rational Numbers - Detailed Explanation & Examples",
                "topic": "Rational Numbers",
                "category": "concept_explanation",
                "difficulty": "easy",
                "content": """Rational Numbers - Comprehensive Guide

A rational number is any number that can be expressed as the quotient or fraction p/q of two integers, where p is the numerator and q is a non-zero denominator.

Key Properties:
1. Every integer is a rational number (e.g., 5 = 5/1)
2. Rational numbers can be positive, negative, or zero
3. They can be represented as terminating or repeating decimals
4. The set of rational numbers is denoted by Q

Operations with Rational Numbers:
- Addition: a/b + c/d = (ad + bc)/bd
- Subtraction: a/b - c/d = (ad - bc)/bd
- Multiplication: a/b × c/d = ac/bd
- Division: (a/b) ÷ (c/d) = a/b × d/c = ad/bc (c ≠ 0)

Examples:
1. 3/4 + 1/2 = 3/4 + 2/4 = 5/4 = 1.25
2. 2/3 × 3/4 = 6/12 = 1/2
3. 5/6 ÷ 2/3 = 5/6 × 3/2 = 15/12 = 5/4

Common Misconceptions:
- Not all decimals are rational (π, √2 are irrational)
- Division by zero is undefined
- Simplifying fractions doesn't change the value

Real-world Applications:
- Financial calculations (interest rates, discounts)
- Measurements and ratios
- Probability calculations
- Cooking and recipes""",
                "source_path": "supplemental/math/rational_numbers_explanation.md",
            },
            {
                "title": "Linear Equations - Step-by-Step Solving Methods",
                "topic": "Linear Equations in One Variable",
                "category": "problem_solving",
                "difficulty": "medium",
                "content": """Linear Equations in One Variable - Solving Guide

A linear equation in one variable is an equation of the form ax + b = 0, where a and b are real numbers and a ≠ 0.

Standard Form: ax + b = 0
Solution: x = -b/a

Step-by-Step Method:
1. Simplify both sides (remove parentheses, combine like terms)
2. Move variable terms to one side, constants to the other
3. Combine like terms
4. Isolate the variable by dividing by its coefficient
5. Check your answer by substituting back

Example 1: 3x + 5 = 14
- Subtract 5: 3x = 9
- Divide by 3: x = 3
- Check: 3(3) + 5 = 9 + 5 = 14 ✓

Example 2: 2(x - 4) = 3x + 1
- Distribute: 2x - 8 = 3x + 1
- Move x terms: 2x - 3x = 1 + 8
- Combine: -x = 9
- Divide by -1: x = -9
- Check: 2(-9 - 4) = 2(-13) = -26; 3(-9) + 1 = -27 + 1 = -26 ✓

Example 3: (x/2) + 3 = (x/3) + 5
- Multiply by LCM (6): 3x + 18 = 2x + 30
- Subtract 2x: x + 18 = 30
- Subtract 18: x = 12
- Check: 12/2 + 3 = 6 + 3 = 9; 12/3 + 5 = 4 + 5 = 9 ✓

Word Problem Strategy:
1. Identify the unknown → assign variable
2. Translate words to equation
3. Solve the equation
4. Interpret the solution in context

Common Errors to Avoid:
- Forgetting to distribute negative signs
- Not applying operations to both sides
- Sign errors when moving terms
- Not checking the solution""",
                "source_path": "supplemental/math/linear_equations_guide.md",
            },
            {
                "title": "Understanding Quadrilaterals - Properties & Classification",
                "topic": "Understanding Quadrilaterals",
                "category": "concept_explanation",
                "difficulty": "medium",
                "content": """Quadrilaterals - Properties and Classification

A quadrilateral is a polygon with four sides, four vertices, and four angles. The sum of interior angles is always 360°.

Types of Quadrilaterals:

1. Parallelogram
- Opposite sides parallel and equal
- Opposite angles equal
- Diagonals bisect each other
- Adjacent angles supplementary

2. Rectangle (special parallelogram)
- All angles = 90°
- Diagonals equal and bisect each other

3. Square (special rectangle)
- All sides equal
- All angles = 90°
- Diagonals equal, perpendicular, bisect each other at 90°

4. Rhombus (special parallelogram)
- All sides equal
- Opposite angles equal
- Diagonals perpendicular, bisect each other at 90°
- Diagonals bisect angles

5. Trapezium (Trapezoid)
- One pair of opposite sides parallel
- Non-parallel sides called legs

6. Kite
- Two pairs of adjacent sides equal
- One pair of opposite angles equal
- Diagonals perpendicular

Properties Summary Table:
| Property | Parallelogram | Rectangle | Square | Rhombus | Trapezium |
|----------|---------------|-----------|--------|---------|-----------|
| Opp sides parallel | Yes | Yes | Yes | Yes | One pair |
| Opp sides equal | Yes | Yes | Yes | Yes | No |
| All sides equal | No | No | Yes | Yes | No |
| All angles 90° | No | Yes | Yes | No | No |
| Diagonals equal | No | Yes | Yes | No | No |
| Diagonals bisect | Yes | Yes | Yes | Yes | No |
| Diagonals ⊥ | No | No | Yes | Yes | Maybe |

Angle Sum Property:
- Sum of interior angles = (n-2) × 180° = 360° for quadrilaterals
- Exterior angle sum = 360°

Construction Problems:
- Given 4 sides and 1 diagonal
- Given 3 sides and 2 diagonals
- Given 2 adjacent sides and 3 angles
- Given 3 sides and 2 included angles

Key Theorems:
1. Diagonal of parallelogram divides it into two congruent triangles
2. In a parallelogram, opposite sides are equal
3. If diagonals bisect each other, it's a parallelogram""",
                "source_path": "supplemental/math/quadrilaterals_properties.md",
            },
            {
                "title": "Data Handling - Mean, Median, Mode & Probability",
                "topic": "Data Handling",
                "category": "concept_explanation",
                "difficulty": "easy",
                "content": """Data Handling - Statistics and Probability

Measures of Central Tendency:

1. Mean (Average)
Mean = Sum of all observations / Number of observations
For grouped data: Mean = Σ(fx) / Σf where f = frequency, x = value

2. Median
Middle value when data is arranged in order
- Odd number of observations: middle value
- Even number: average of two middle values
For grouped data: Median = L + [(N/2 - CF)/f] × h

3. Mode
Value that occurs most frequently
For grouped data: Mode = L + [(f₁ - f₀)/(2f₁ - f₀ - f₂)] × h

Relationship: Mode ≈ 3 × Median - 2 × Mean (for moderately skewed data)

Data Representation:
- Bar graphs: Compare categories
- Histograms: Continuous data frequency
- Pie charts: Proportions of whole
- Line graphs: Trends over time
- Frequency polygons: Shape of distribution

Probability Basics:
P(E) = Number of favorable outcomes / Total number of outcomes
0 ≤ P(E) ≤ 1
P(sure event) = 1
P(impossible event) = 0
P(E) + P(not E) = 1

Examples:
1. Dice roll: P(even) = 3/6 = 1/2
2. Card draw: P(heart) = 13/52 = 1/4
3. Coin toss: P(head) = 1/2

Compound Events:
- Independent: P(A and B) = P(A) × P(B)
- Mutually exclusive: P(A or B) = P(A) + P(B)
- Non-mutually exclusive: P(A or B) = P(A) + P(B) - P(A and B)

Real-world Applications:
- Weather forecasting
- Insurance risk assessment
- Sports statistics
- Market research""",
                "source_path": "supplemental/math/data_handling_stats.md",
            },
            {
                "title": "Squares and Square Roots - Methods & Applications",
                "topic": "Squares and Square Roots",
                "category": "problem_solving",
                "difficulty": "medium",
                "content": """Squares and Square Roots - Complete Guide

Square of a Number:
n² = n × n
Properties:
- Square of even number is even
- Square of odd number is odd
- Square ends in 0, 1, 4, 5, 6, or 9
- Numbers ending in 2, 3, 7, 8 are never perfect squares

Patterns in Squares:
1² = 1
11² = 121
111² = 12321
1111² = 1234321

Sum of first n odd numbers = n²
1 + 3 + 5 + ... + (2n-1) = n²

Square Root Methods:

1. Prime Factorization Method:
√144 = √(2×2×2×2×3×3) = 2×2×3 = 12

2. Long Division Method:
Step-by-step for √529:
  23
  √529
  -4
   43)129
    -129
      0

3. Estimation Method:
√50 ≈ 7.07 (since 7² = 49, 8² = 64)

Properties of Square Roots:
- √(a×b) = √a × √b
- √(a/b) = √a / √b
- √a² = |a|

Pythagorean Triplets:
For any m > 1: (2m, m²-1, m²+1) forms a triplet
m=2: (4, 3, 5) → 3² + 4² = 5²
m=3: (6, 8, 10) → 6² + 8² = 10²

Applications:
- Finding side of square given area
- Distance formula in coordinate geometry
- Pythagorean theorem problems
- Simplifying radical expressions

Common Perfect Squares to Memorize:
1²=1, 2²=4, 3²=9, 4²=16, 5²=25, 6²=36, 7²=49, 8²=64, 9²=81, 10²=100
11²=121, 12²=144, 13²=169, 14²=196, 15²=225, 16²=256, 17²=289, 18²=324, 19²=361, 20²=400""",
                "source_path": "supplemental/math/squares_roots.md",
            },
            {
                "title": "Algebraic Expressions and Identities - Expansion & Factorization",
                "topic": "Algebraic Expressions and Identities",
                "category": "problem_solving",
                "difficulty": "hard",
                "content": """Algebraic Expressions and Identities

An algebraic expression is a combination of variables, constants, and arithmetic operations.

Types of Expressions:
- Monomial: 3x², -5y, 7
- Binomial: x + y, a² - b²
- Trinomial: x² + 2x + 1
- Polynomial: Any expression with one or more terms

Standard Identities (MUST MEMORIZE):
1. (a + b)² = a² + 2ab + b²
2. (a - b)² = a² - 2ab + b²
3. (a + b)(a - b) = a² - b²
4. (x + a)(x + b) = x² + (a + b)x + ab
5. (a + b + c)² = a² + b² + c² + 2ab + 2bc + 2ca
6. (a + b)³ = a³ + 3a²b + 3ab² + b³
7. (a - b)³ = a³ - 3a²b + 3ab² - b³
8. a³ + b³ = (a + b)(a² - ab + b²)
9. a³ - b³ = (a - b)(a² + ab + b²)

Expansion Examples:
1. (2x + 3)² = 4x² + 12x + 9
2. (x - 5)(x + 5) = x² - 25
3. (3a + 2b)² = 9a² + 12ab + 4b²
4. (x + 2)(x + 3) = x² + 5x + 6

Factorization:
Reverse of expansion - writing as product of factors

Methods:
1. Common Factor: 6x² + 9x = 3x(2x + 3)
2. Grouping: ax + ay + bx + by = a(x+y) + b(x+y) = (a+b)(x+y)
3. Using Identities:
   x² - 9 = (x - 3)(x + 3) [using a² - b²]
   x² + 6x + 9 = (x + 3)² [using (a+b)²]
4. Splitting Middle Term:
   x² + 5x + 6 = x² + 2x + 3x + 6 = x(x+2) + 3(x+2) = (x+2)(x+3)

Division of Algebraic Expressions:
- Monomial ÷ Monomial: (6x³) ÷ (2x) = 3x²
- Polynomial ÷ Monomial: (4x³ + 8x²) ÷ 2x = 2x² + 4x
- Polynomial ÷ Polynomial: Use long division

Applications:
- Simplifying complex expressions
- Solving quadratic equations
- Geometry problems (area, volume)
- Number patterns""",
                "source_path": "supplemental/math/algebraic_identities.md",
            },
            {
                "title": "Mensuration - Area & Volume Formulas with Examples",
                "topic": "Mensuration",
                "category": "formula_reference",
                "difficulty": "medium",
                "content": """Mensuration - Complete Formula Guide

2D Shapes - Area and Perimeter:

Rectangle:
Area = length × breadth
Perimeter = 2(length + breadth)
Diagonal = √(l² + b²)

Square:
Area = side² = ½ × diagonal²
Perimeter = 4 × side
Diagonal = side × √2

Triangle:
Area = ½ × base × height
Perimeter = sum of three sides
Heron's formula: Area = √[s(s-a)(s-b)(s-c)] where s = (a+b+c)/2

Equilateral Triangle:
Area = (√3/4) × side²
Height = (√3/2) × side

Parallelogram:
Area = base × height
Perimeter = 2(sum of adjacent sides)

Rhombus:
Area = ½ × d₁ × d₂ (d₁, d₂ are diagonals)
Perimeter = 4 × side

Trapezium:
Area = ½ × (sum of parallel sides) × height

Circle:
Area = πr²
Circumference = 2πr
Semicircle Area = ½πr²
Semicircle Perimeter = πr + 2r
Quadrant Area = ¼πr²

3D Shapes - Surface Area and Volume:

Cube (side = a):
Lateral Surface Area = 4a²
Total Surface Area = 6a²
Volume = a³
Diagonal = a√3

Cuboid (l, b, h):
Lateral Surface Area = 2h(l + b)
Total Surface Area = 2(lb + bh + hl)
Volume = l × b × h
Diagonal = √(l² + b² + h²)

Cylinder (radius r, height h):
Curved Surface Area = 2πrh
Total Surface Area = 2πr(r + h)
Volume = πr²h

Cone (radius r, height h, slant height l):
Curved Surface Area = πrl
Total Surface Area = πr(r + l)
Volume = ⅓πr²h
l = √(r² + h²)

Sphere (radius r):
Surface Area = 4πr²
Volume = ⁴/₃πr³

Hemisphere:
Curved Surface Area = 2πr²
Total Surface Area = 3πr²
Volume = ²/₃πr³

Unit Conversions:
1 cm³ = 1 mL
1000 cm³ = 1 L
1 m³ = 1000 L = 1 kL

Problem Solving Tips:
1. Identify the shape
2. List given dimensions
3. Choose correct formula
4. Substitute and solve
5. Check units
6. Verify answer is reasonable""",
                "source_path": "supplemental/math/mensuration_formulas.md",
            },
            {
                "title": "Exponents and Powers - Laws & Practice Problems",
                "topic": "Exponents and Powers",
                "category": "concept_explanation",
                "difficulty": "easy",
                "content": """Exponents and Powers - Laws and Applications

Exponential Notation:
aⁿ = a × a × a × ... (n times)
a = base, n = exponent/power

Laws of Exponents (MUST MEMORIZE):
1. aᵐ × aⁿ = aᵐ⁺ⁿ (Product Rule)
2. aᵐ ÷ aⁿ = aᵐ⁻ⁿ (Quotient Rule)
3. (aᵐ)ⁿ = aᵐⁿ (Power Rule)
4. a⁰ = 1 (a ≠ 0) (Zero Exponent)
5. a⁻ⁿ = 1/aⁿ (Negative Exponent)
6. (ab)ⁿ = aⁿbⁿ (Power of Product)
7. (a/b)ⁿ = aⁿ/bⁿ (Power of Quotient)

Special Cases:
- (-1)ᵉᵛᵉⁿ = 1, (-1)ᵒᵈᵈ = -1
- 1ⁿ = 1 for any n
- 0ⁿ = 0 for n > 0

Standard Form (Scientific Notation):
Express very large or small numbers as k × 10ⁿ where 1 ≤ k < 10, n is integer

Examples:
300,000,000 = 3 × 10⁸
0.0000000001 = 1 × 10⁻¹⁰
Mass of Earth ≈ 5.97 × 10²⁴ kg
Size of atom ≈ 1 × 10⁻¹⁰ m

Simplification Examples:
1. 2³ × 2⁴ = 2⁷ = 128
2. 5⁶ ÷ 5² = 5⁴ = 625
3. (3²)³ = 3⁶ = 729
4. 4⁻² = 1/16
5. (2×3)⁴ = 2⁴ × 3⁴ = 16 × 81 = 1296
6. (10/2)³ = 10³/2³ = 1000/8 = 125

Comparing Numbers in Standard Form:
Compare exponents first, then coefficients
3.2 × 10⁵ > 2.1 × 10⁵ (same exponent, compare coefficients)
4.5 × 10³ < 4.5 × 10⁴ (compare exponents)

Applications:
- Distance in astronomy
- Size of microorganisms
- Computer memory (bytes)
- Population growth
- Compound interest calculations

Common Mistakes:
- (a + b)ⁿ ≠ aⁿ + bⁿ (except n=1)
- aᵐ × bᵐ ≠ (ab)ᵐ (unless combined correctly)
- Not applying power to all factors in parentheses""",
                "source_path": "supplemental/math/exponents_powers.md",
            },
            {
                "title": "Factorisation - Methods and Worked Examples",
                "topic": "Factorisation",
                "category": "problem_solving",
                "difficulty": "hard",
                "content": """Factorisation - Complete Guide

Factorisation is writing an algebraic expression as a product of its factors.

Methods of Factorisation:

1. Common Factor Method:
Take out the HCF of all terms
6x² + 9x = 3x(2x + 3)
4a³b² + 8a²b = 4a²b(ab + 2)

2. Regrouping Terms:
Group terms to find common factors
ax + ay + bx + by = a(x+y) + b(x+y) = (a+b)(x+y)
x² + xy + 2x + 2y = x(x+y) + 2(x+y) = (x+2)(x+y)

3. Using Standard Identities:
a² + 2ab + b² = (a+b)²
a² - 2ab + b² = (a-b)²
a² - b² = (a+b)(a-b)
x² + (a+b)x + ab = (x+a)(x+b)

Examples:
x² + 6x + 9 = (x+3)²
x² - 10x + 25 = (x-5)²
x² - 16 = (x+4)(x-4)
x² + 5x + 6 = (x+2)(x+3)
x² - 5x + 6 = (x-2)(x-3)
x² + x - 6 = (x+3)(x-2)

4. Splitting the Middle Term (for ax² + bx + c):
Find two numbers whose sum = b and product = ac
6x² + 11x + 3:
ac = 18, factors of 18 summing to 11: 9 and 2
6x² + 9x + 2x + 3 = 3x(2x+3) + 1(2x+3) = (3x+1)(2x+3)

5. Factorisation of Quadratic Polynomials:
ax² + bx + c = a(x - α)(x - β) where α, β are roots

Advanced Factorisation:
a³ + b³ = (a+b)(a² - ab + b²)
a³ - b³ = (a-b)(a² + ab + b²)
a³ + b³ + c³ - 3abc = (a+b+c)(a²+b²+c²-ab-bc-ca)

Division of Polynomials:
Polynomial ÷ Monomial: Divide each term
Polynomial ÷ Polynomial: Long division method

Applications:
- Simplifying rational expressions
- Solving quadratic equations
- Finding HCF and LCM of polynomials
- Graphing polynomials (x-intercepts)

Practice Problems:
1. Factorise: x² - 8x + 15
2. Factorise: 2x² + 7x + 3
3. Factorise: a² - 2ab + b² - c²
4. Divide: (x³ - 27) ÷ (x - 3)""",
                "source_path": "supplemental/math/factorisation_methods.md",
            },
        ]

    def _get_science_supplemental_content(self) -> List[dict]:
        """Get supplemental science content."""
        return [
            {
                "title": "Crop Production - Agricultural Practices & Modern Techniques",
                "topic": "Crop Production and Management",
                "category": "concept_explanation",
                "difficulty": "medium",
                "content": """Crop Production and Management - Comprehensive Guide

Agriculture is the science and art of cultivating soil, growing crops, and raising livestock.

Agricultural Practices:

1. Preparation of Soil
- Ploughing: Loosening and turning soil
- Levelling: Making soil surface even
- Manuring: Adding organic matter

2. Sowing
- Selecting good quality seeds
- Proper spacing and depth
- Methods: Broadcasting, drilling, dibbling, transplanting

3. Adding Manure and Fertilizers
- Manure: Organic (compost, vermicompost, green manure)
- Fertilizers: Chemical (NPK - Nitrogen, Phosphorus, Potassium)
- Biofertilizers: Microorganisms enhancing soil fertility

4. Irrigation
Traditional: Moat, chain pump, dhekli, rahat
Modern: Sprinkler system, drip irrigation

5. Weed Control
- Mechanical: Hand pulling, hoeing
- Chemical: Weedicides (2,4-D, MCPA)
- Biological: Using insects/organisms

6. Harvesting
- Cutting mature crops
- Threshing: Separating grains from chaff
- Winnowing: Separating grains from husk

7. Storage
- Drying grains properly
- Airtight containers
- Fumigation for pests

Crop Seasons in India:
- Kharif (Monsoon): June-October (rice, maize, cotton, groundnut)
- Rabi (Winter): October-March (wheat, gram, pea, mustard)
- Zaid (Summer): March-June (watermelon, cucumber, vegetables)

Modern Techniques:
- Crop rotation: Different crops in sequence
- Intercropping: Two or more crops simultaneously
- Mixed cropping: Multiple crops mixed
- Organic farming: No synthetic chemicals
- Precision farming: Technology-based management

Green Revolution:
High-yielding varieties (HYV) + irrigation + fertilizers
Norman Borlaug, M.S. Swaminathan

Sustainable Agriculture:
- Maintaining soil health
- Water conservation
- Biodiversity preservation
- Reducing chemical inputs""",
                "source_path": "supplemental/science/crop_production.md",
            },
            {
                "title": "Microorganisms - Types, Uses & Harmful Effects",
                "topic": "Microorganisms: Friend and Foe",
                "category": "concept_explanation",
                "difficulty": "easy",
                "content": """Microorganisms - Friends and Foes

Microorganisms are tiny living organisms invisible to naked eye.

Types of Microorganisms:

1. Bacteria
- Shapes: Cocci (spherical), Bacilli (rod), Spirilla (spiral)
- Structure: Cell wall, membrane, cytoplasm, DNA (no nucleus)
- Reproduction: Binary fission
- Examples: Lactobacillus, Rhizobium, Streptococcus

2. Fungi
- Yeast (unicellular), Moulds (multicellular)
- Saprotrophic nutrition
- Reproduce by spores
- Examples: Yeast, Penicillium, Aspergillus

3. Protozoa
- Unicellular, animal-like
- Move by cilia, flagella, pseudopodia
- Examples: Amoeba, Paramecium, Plasmodium

4. Algae
- Plant-like, photosynthetic
- Unicellular or multicellular
- Examples: Chlamydomonas, Spirogyra, Volvox

5. Viruses
- Non-living outside host
- Genetic material (DNA/RNA) + protein coat
- Replicate only inside living cells
- Examples: Tobacco mosaic virus, HIV, Coronavirus

Useful Microorganisms:

Food Production:
- Curd: Lactobacillus converts lactose → lactic acid
- Bread: Yeast (CO₂ makes dough rise)
- Cheese, pickles, vinegar, alcohol

Medicine:
- Antibiotics: Penicillin (Penicillium), Streptomycin
- Vaccines: Weakened/dead microbes trigger immunity
- Insulin production: Genetically modified bacteria

Agriculture:
- Nitrogen fixation: Rhizobium, Azotobacter, blue-green algae
- Decomposition: Recycle nutrients
- Biogas: Methanogens from organic waste

Environment:
- Sewage treatment: Bacteria decompose waste
- Oil spill cleanup: Oil-eating bacteria
- Composting

Harmful Microorganisms:

Human Diseases:
- Bacteria: Tuberculosis, Cholera, Typhoid, Tetanus
- Viruses: Flu, Measles, Polio, AIDS, COVID-19
- Protozoa: Malaria (Plasmodium), Amoebiasis
- Fungi: Ringworm, Athlete's foot

Plant Diseases:
- Citrus canker (bacteria)
- Rust of wheat (fungi)
- Yellow vein mosaic of bhindi (virus)

Food Poisoning:
- Salmonella, E. coli, Clostridium botulinum

Prevention:
- Vaccination
- Hygiene (hand washing, clean water)
- Proper food storage/cooking
- Vector control (mosquitoes)
- Pasteurization of milk""",
                "source_path": "supplemental/science/microorganisms.md",
            },
            {
                "title": "Force and Pressure - Concepts, Formulas & Applications",
                "topic": "Force and Pressure",
                "category": "concept_explanation",
                "difficulty": "medium",
                "content": """Force and Pressure - Physics Fundamentals

Force:
A push or pull acting on an object that changes or tends to change its state of motion, direction, or shape.

Unit: Newton (N) = kg·m/s²

Types of Forces:
1. Contact Forces: Muscular, friction, normal, tension
2. Non-contact Forces: Gravitational, magnetic, electrostatic

Effects of Force:
- Change speed (accelerate/decelerate)
- Change direction
- Change shape/size
- Start/stop motion

Newton's Laws of Motion:
1. First Law (Inertia): Object at rest stays at rest, in motion stays in motion unless acted upon by net force
2. Second Law: F = ma (Force = mass × acceleration)
3. Third Law: Action-reaction pairs (equal, opposite, different bodies)

Friction:
Force opposing relative motion between surfaces in contact
- Static friction: Prevents motion starting
- Sliding/kinetic friction: Opposes ongoing motion
- Rolling friction: Rolling objects (least)
- Fluid friction: Objects in fluids

Advantages: Walking, writing, braking, holding
Disadvantages: Wear, heat, energy loss
Reducing: Lubricants, ball bearings, streamlining, polishing

Pressure:
Force per unit area: P = F/A
Unit: Pascal (Pa) = N/m²
1 atm = 101,325 Pa = 760 mm Hg

Pressure in Fluids:
- Increases with depth: P = ρgh (ρ = density, g = gravity, h = depth)
- Same at same horizontal level
- Acts equally in all directions (Pascal's Law)

Atmospheric Pressure:
Weight of air column above
- Decreases with altitude
- Measured by barometer
- Applications: Drinking straw, syringe, suction cup, vacuum cleaner

Applications of Pressure:
- Hydraulic systems (Pascal's law): Lift, brakes
- Pneumatic systems: Compressed air tools
- Blood pressure measurement
- Weather forecasting (barometer)

Thrust:
Force acting perpendicular to surface
Thrust = Pressure × Area

Buoyancy:
Upward force by fluid on immersed object
Archimedes' Principle: Buoyant force = Weight of displaced fluid
- Float: Density < fluid density
- Sink: Density > fluid density
- Neutral: Density = fluid density""",
                "source_path": "supplemental/science/force_pressure.md",
            },
            {
                "title": "Light - Reflection, Refraction & Optical Instruments",
                "topic": "Light",
                "category": "concept_explanation",
                "difficulty": "medium",
                "content": """Light - Reflection, Refraction and Optical Instruments

Light is a form of energy that enables vision. It travels in straight lines (rectilinear propagation).

Nature of Light:
- Wave-particle duality
- Speed in vacuum: 3 × 10⁸ m/s
- Does not need medium (travels in vacuum)

Reflection:
Light bouncing off a surface

Laws of Reflection:
1. Angle of incidence = Angle of reflection (∠i = ∠r)
2. Incident ray, reflected ray, normal lie in same plane

Types of Reflection:
- Regular (specular): Smooth surface (mirror) - clear image
- Diffuse (irregular): Rough surface - scattered light

Plane Mirror:
- Virtual, erect, same size
- Laterally inverted
- Distance of image = Distance of object
- Multiple mirrors: n = 360/θ - 1 images

Spherical Mirrors:
Concave (converging): Focus real, used in torches, shaving mirrors
Convex (diverging): Focus virtual, used in rear-view mirrors

Mirror Formula: 1/f = 1/v + 1/u
Magnification: m = -v/u = h'/h

Refraction:
Bending of light when passing between media of different optical densities

Laws of Refraction (Snell's Law):
1. Incident ray, refracted ray, normal in same plane
2. sin i / sin r = constant = n₂₁ (refractive index)

Refractive Index: n = speed in vacuum / speed in medium
- Absolute: n = c/v
- Relative: n₂₁ = v₁/v₂ = n₂/n₁

Total Internal Reflection:
When light travels from denser to rarer medium at angle > critical angle
Critical angle: sin C = 1/n

Applications: Optical fibers, diamonds, mirages, prism binoculars

Lenses:
Convex (converging): Thicker at center
Concave (diverging): Thinner at center

Lens Formula: 1/f = 1/v - 1/u
Power of Lens: P = 1/f (in meters) → Dioptre (D)
Convex: +ve power, Concave: -ve power

Optical Instruments:

Human Eye:
Cornea → Aqueous humour → Pupil → Lens → Vitreous humour → Retina
- Accommodation: Lens changes focal length
- Near point: 25 cm (normal)
- Far point: Infinity
Defects: Myopia (concave lens), Hypermetropia (convex lens), Presbyopia

Microscope:
Compound: Objective + Eyepiece
Magnification = m_obj × m_eye

Telescope:
Astronomical: Two convex lenses
Terrestrial: Additional erecting lens

Dispersion:
Splitting of white light into 7 colors (VIBGYOR)
Prism: Refracts different colors by different amounts
Rainbow: Natural dispersion by water droplets""",
                "source_path": "supplemental/science/light_optics.md",
            },
            {
                "title": "Pollution of Air and Water - Causes, Effects & Prevention",
                "topic": "Pollution of Air and Water",
                "category": "concept_explanation",
                "difficulty": "easy",
                "content": """Pollution of Air and Water - Environmental Science

Air Pollution:
Contamination of air by harmful substances

Major Air Pollutants:
1. Carbon Monoxide (CO): Incomplete combustion of fuels
2. Carbon Dioxide (CO₂): Burning fossil fuels, respiration - greenhouse gas
3. Nitrogen Oxides (NOₓ): Vehicle exhaust, power plants
4. Sulphur Dioxide (SO₂): Burning coal, industrial processes
5. Particulate Matter (PM2.5, PM10): Dust, smoke, soot
6. Chlorofluorocarbons (CFCs): Refrigerants, aerosols - ozone depletion
7. Lead: Leaded petrol (phased out), batteries
8. Ground-level Ozone (O₃): Secondary pollutant from NOₓ + VOCs + sunlight

Sources:
- Natural: Volcanoes, forest fires, dust storms
- Human-made: Vehicles, industries, power plants, agriculture, domestic

Effects of Air Pollution:
Health: Respiratory diseases, asthma, lung cancer, heart disease
Environment: Acid rain, global warming, ozone depletion, smog
Buildings: Corrosion, discoloration (Taj Mahal yellowing)

Acid Rain:
SO₂ + H₂O → H₂SO₃ (sulphurous acid)
NO₂ + H₂O → HNO₃ (nitric acid)
pH < 5.6
Damages: Crops, forests, aquatic life, buildings

Greenhouse Effect & Global Warming:
CO₂, CH₄, N₂O, CFCs trap heat
Consequences: Rising temperature, melting ice, sea level rise, extreme weather

Water Pollution:
Contamination of water bodies

Sources:
- Point source: Pipes, drains (identifiable)
- Non-point source: Agricultural runoff, urban runoff (diffuse)

Pollutants:
- Organic: Sewage, food waste (BOD - Biochemical Oxygen Demand)
- Inorganic: Heavy metals, acids, salts
- Nutrients: Nitrogen, phosphorus (eutrophication)
- Pathogens: Bacteria, viruses, parasites
- Thermal: Hot water from industries
- Oil: Spills, runoff

Effects:
- Eutrophication: Algal blooms → oxygen depletion → fish death
- Waterborne diseases: Cholera, typhoid, hepatitis
- Bioaccumulation: Heavy metals in food chain
- Marine life destruction

Prevention and Control:

Air:
- Cleaner fuels (CNG, LPG, electric)
- Emission standards (Bharat Stage norms)
- Public transport, carpooling
- Afforestation
- Industrial filters, scrubbers
- Renewable energy

Water:
- Sewage treatment plants (primary, secondary, tertiary)
- Industrial effluent treatment
- Rainwater harvesting
- Reduce, reuse, recycle
- Organic farming (less chemical runoff)
- Community awareness

Government Initiatives:
- National Clean Air Programme (NCAP)
- Namami Gange (Ganga rejuvenation)
- Swachh Bharat Mission
- Plastic Waste Management Rules
- BS-VI emission norms

Individual Actions:
- Use public transport
- Conserve energy
- Plant trees
- Proper waste segregation
- Avoid single-use plastics
- Report pollution""",
                "source_path": "supplemental/science/pollution.md",
            },
        ]

    def _get_english_supplemental_content(self) -> List[dict]:
        """Get supplemental English content."""
        return [
            {
                "title": "English Grammar - Tenses Comprehensive Guide",
                "topic": "Grammar - Tenses",
                "category": "grammar_reference",
                "difficulty": "medium",
                "content": """English Grammar - Tenses Complete Guide

Tense indicates the time of action and its state of completion.

Present Tenses:
1. Simple Present: I play (habitual, universal truth, scheduled future)
2. Present Continuous: I am playing (now, temporary, planned future)
3. Present Perfect: I have played (completed, relevance to present)
4. Present Perfect Continuous: I have been playing (started past, continuing)

Past Tenses:
1. Simple Past: I played (completed past action)
2. Past Continuous: I was playing (ongoing at specific past time)
3. Past Perfect: I had played (completed before another past action)
4. Past Perfect Continuous: I had been playing (duration before past point)

Future Tenses:
1. Simple Future: I will play (prediction, spontaneous decision)
2. Future Continuous: I will be playing (ongoing at future time)
3. Future Perfect: I will have played (completed by future time)
4. Future Perfect Continuous: I will have been playing (duration by future time)

Time Expressions:
Present: always, usually, now, at present, already, just, yet, since, for
Past: yesterday, last week, in 2020, ago, when
Future: tomorrow, next week, soon, later, by 2025

Structure Patterns:
Simple: S + V¹/Vs + O
Continuous: S + is/am/are/was/were/will be + V⁴ + O
Perfect: S + has/have/had/will have + V³ + O
Perfect Continuous: S + has/have/had/will have + been + V⁴ + O

Active vs Passive Voice:
Active: S + V + O
Passive: O + be + V³ + by + S
Only transitive verbs have passive forms

Common Errors:
- Wrong tense sequence in reported speech
- Confusing present perfect with simple past
- Using will after when/if (use present)
- Missing auxiliary verbs

Practice:
1. She _____ (write) a letter now. → is writing
2. I _____ (finish) my homework. → have finished
3. They _____ (play) since morning. → have been playing
4. He _____ (go) to school yesterday. → went""",
                "source_path": "supplemental/english/grammar_tenses.md",
            },
            {
                "title": "Vocabulary Building - Synonyms, Antonyms & Word Formation",
                "topic": "Vocabulary",
                "category": "vocabulary_builder",
                "difficulty": "easy",
                "content": """Vocabulary Building - Strategies and Practice

Word Formation:

Prefixes (change meaning):
un- (not): unhappy, unfair
re- (again): rewrite, rebuild
pre- (before): preview, predict
mis- (wrong): misunderstand, misplace
dis- (opposite): disagree, disappear
im-/in-/ir-/il- (not): impossible, incorrect, irregular, illegal
over- (excessive): overeat, overconfident
under- (insufficient): underestimate, underpaid

Suffixes (change word class):
-er/-or (person): teacher, actor
-tion/-sion (noun): education, decision
-ment (noun): development, agreement
-ness (noun): happiness, darkness
-ful (adj): helpful, beautiful
-less (adj): helpless, careless
-ly (adverb): quickly, slowly
-able/-ible (adj): readable, visible
-ive (adj): active, creative
-ous (adj): dangerous, famous

Compound Words:
Noun + Noun: toothpaste, classroom
Adj + Noun: greenhouse, blackboard
Verb + Noun: washroom, playground
Prep + Noun: underground, overhead

Synonyms (similar meaning):
Happy: joyful, delighted, cheerful, content
Sad: sorrowful, unhappy, melancholy
Big: large, huge, enormous, massive
Small: tiny, little, miniature
Fast: quick, rapid, swift, speedy
Slow: sluggish, leisurely
Beautiful: pretty, lovely, gorgeous, attractive
Ugly: hideous, unattractive
Smart: intelligent, clever, bright
Stupid: foolish, silly, ignorant

Antonyms (opposite meaning):
Hot ↔ Cold
Light ↔ Dark/Heavy
Day ↔ Night
Up ↔ Down
In ↔ Out
On ↔ Off
Open ↔ Close
Start ↔ End/Finish
Win ↔ Lose
Pass ↔ Fail

Confusing Word Pairs:
Affect (verb) / Effect (noun)
Accept (receive) / Except (excluding)
Advice (noun) / Advise (verb)
All ready (prepared) / Already (by now)
Beside (next to) / Besides (in addition)
Complement (complete) / Compliment (praise)
Principal (main/head) / Principle (rule)
Stationary (still) / Stationery (paper)
Their (possessive) / There (place) / They're (they are)
Your (possessive) / You're (you are)

Idioms and Phrases:
- Piece of cake: Very easy
- Break a leg: Good luck
- Hit the nail on the head: Exactly right
- Cost an arm and a leg: Very expensive
- Once in a blue moon: Very rarely
- Under the weather: Sick
- See eye to eye: Agree
- Let the cat out of the bag: Reveal secret""",
                "source_path": "supplemental/english/vocabulary.md",
            },
            {
                "title": "Writing Skills - Essay, Letter & Story Writing Formats",
                "topic": "Writing Skills",
                "category": "writing_guide",
                "difficulty": "medium",
                "content": """Writing Skills - Formats and Techniques

Essay Writing:

Structure:
1. Introduction (10%)
- Hook: Quote, question, fact, anecdote
- Background context
- Thesis statement (main argument)

2. Body Paragraphs (80%)
- Topic sentence
- Supporting details (examples, facts, quotes)
- Explanation/analysis
- Transition to next paragraph

3. Conclusion (10%)
- Restate thesis (different words)
- Summarize main points
- Final thought/call to action

Types of Essays:
- Narrative: Tell a story
- Descriptive: Paint a picture with words
- Expository: Explain, inform
- Persuasive/Argumentative: Convince reader
- Compare/Contrast: Similarities and differences

Letter Writing:

Formal Letter:
[Sender's Address]
[Date]
[Receiver's Address]
Subject: [Brief subject]
Salutation: Sir/Madam,
Body: Introduction → Details → Request/Action → Closing
Complimentary Close: Yours faithfully,
[Signature]
[Name]

Informal Letter:
[Address]
[Date]
Dear [Name],
Body: Friendly, conversational
Closing: Yours lovingly / With love,
[Name]

Email Format:
To: recipient@domain.com
Cc: (optional)
Subject: Clear, concise
Salutation: Dear Sir/Madam / Hi [Name],
Body: Brief, structured
Sign-off: Regards / Best regards,
[Name]
[Designation]

Story Writing:

Elements:
- Setting: Time, place, atmosphere
- Characters: Protagonist, antagonist, supporting
- Plot: Beginning → Rising action → Climax → Falling action → Resolution
- Conflict: Internal (self) / External (others, nature, society)
- Theme: Central message

Techniques:
- Show, don't tell
- Dialogue for character revelation
- Sensory details
- Varied sentence structure
- Foreshadowing

Creative Writing Tips:
1. Read widely
2. Write daily
3. Use strong verbs
4. Avoid clichés
5. Edit ruthlessly
6. Get feedback

Notice Writing:
FORMAT:
NOTICE
[School/Organization Name]
[Date]
[Title/Subject]
[Body: What, When, Where, Who, Contact]
[Name]
[Designation]

Message Writing:
FORMAT:
MESSAGE
[Date] [Time]
[Recipient Name]
[Body: Concise, essential info only]
[Sender Name]

Diary Entry:
[Date] [Day]
[Time]
Dear Diary,
[Personal thoughts, feelings, events in first person]
[Name]""",
                "source_path": "supplemental/english/writing_skills.md",
            },
            {
                "title": "Reading Comprehension - Strategies & Practice",
                "topic": "Reading Comprehension",
                "category": "skill_guide",
                "difficulty": "easy",
                "content": """Reading Comprehension - Strategies for Success

Types of Questions:

1. Literal (Direct) Questions:
- Answers explicitly stated in text
- Who, what, when, where, how many
- Keywords: according to the passage, the author states

2. Inferential Questions:
- Answers implied, not directly stated
- Why, how, what does this suggest
- Requires reading between lines
- Keywords: implies, suggests, can be inferred

3. Vocabulary Questions:
- Meaning of word/phrase in context
- Synonym/antonym from passage
- Keywords: means, refers to, synonymous with

4. Main Idea/Theme Questions:
- Central message of passage
- Best title for passage
- Author's purpose

5. Tone/Attitude Questions:
- Author's feelings toward subject
- Keywords: tone, attitude, perspective

Reading Strategies:

SQ3R Method:
Survey: Skim headings, subheadings, first/last paragraphs
Question: Turn headings into questions
Read: Read actively, answer questions
Recite: Summarize in own words
Review: Go over notes

Active Reading Techniques:
- Underline key points
- Circle unknown words
- Write margin notes
- Identify text structure (cause-effect, compare-contrast, problem-solution, chronological)

Skimming vs Scanning:
Skimming: Quick overview for main idea
Scanning: Looking for specific information

Time Management:
- Read questions first (know what to look for)
- Don't get stuck on difficult words
- Use context clues
- Answer easy questions first

Context Clues for Vocabulary:
- Definition: "X, which is Y, ..."
- Example: "Fruits such as apples, oranges..."
- Contrast: "Unlike X, Y is..."
- Inference: Use surrounding sentences
- Root words: Prefix + root + suffix

Practice Passage Analysis:
1. Identify topic (first sentence often)
2. Find main idea (thesis)
3. Note supporting details
4. Recognize author's tone
5. Understand organization

Common Traps:
- Extreme words: always, never, all, none
- Opinion vs fact
- Irrelevant details
- Assumptions not in text
- "Not" questions (read carefully)""",
                "source_path": "supplemental/english/reading_comprehension.md",
            },
        ]

    async def _get_or_create_topic(self, subject_id: UUID, topic_name: str) -> Topic | None:
        """Find existing topic or return None."""
        from sqlalchemy import select
        stmt = select(Topic).where(Topic.subject_id == subject_id, Topic.name.ilike(f"%{topic_name}%"))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()