abstract class Shape {

    abstract void calculateArea();

    void display() {
        System.out.println("Calculating Shape Area");
    }
}

class Circle extends Shape {

    double radius = 5;

    @Override
    void calculateArea() {
        double area = Math.PI * radius * radius;
        System.out.println("Area of Circle: " + area);
    }
}

class Rectangle extends Shape {

    int length = 10;
    int width = 5;

    @Override
    void calculateArea() {
        int area = length * width;
        System.out.println("Area of Rectangle: " + area);
    }
}

public class AbstractionExample {

    public static void main(String[] args) {

        Shape s1 = new Circle();
        Shape s2 = new Rectangle();

        s1.display();
        s1.calculateArea();

        s2.display();
        s2.calculateArea();
    }
}
