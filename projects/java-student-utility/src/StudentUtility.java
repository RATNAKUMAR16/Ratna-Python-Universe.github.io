public final class StudentUtility {
    private StudentUtility() { }
    public static void main(String[] args) {
        StudentRecord example = new StudentRecord("Example", 72);
        System.out.println(example.summary());
    }
}
