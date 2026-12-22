public final class StudentRecord {
    private final String label;
    private final double score;

    public StudentRecord(String label, double score) {
        if (label == null || label.isBlank()) throw new IllegalArgumentException("label is required");
        if (!Double.isFinite(score) || score < 0 || score > 100) throw new IllegalArgumentException("score must be 0..100");
        this.label = label;
        this.score = score;
    }

    public String label() { return label; }
    public double score() { return score; }
    public String classification() { return score >= 50 ? "pass" : "below-threshold"; }
    public String summary() { return label + ": " + score + " (" + classification() + ")"; }
}
