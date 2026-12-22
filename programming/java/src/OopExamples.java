import java.util.ArrayList;
import java.util.List;

abstract class Shape {
    abstract double area();
}

final class Rectangle extends Shape {
    private final double width;
    private final double height;
    Rectangle(double width, double height) {
        if (width <= 0 || height <= 0) throw new IllegalArgumentException("dimensions must be positive");
        this.width = width;
        this.height = height;
    }
    @Override double area() { return width * height; }
}

public final class OopExamples {
    private OopExamples() { }
    public static double parsePositive(String text) {
        double value = Double.parseDouble(text);
        if (!Double.isFinite(value) || value <= 0) throw new IllegalArgumentException("value must be positive and finite");
        return value;
    }
    public static void main(String[] args) {
        try {
            List<Shape> shapes = new ArrayList<>();
            shapes.add(new Rectangle(parsePositive("3"), parsePositive("4")));
            for (Shape shape : shapes) System.out.println("area=" + shape.area());
        } catch (NumberFormatException | IllegalArgumentException error) {
            System.err.println("Invalid example input: " + error.getMessage());
        }
    }
}
