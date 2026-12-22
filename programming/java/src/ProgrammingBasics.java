import java.util.ArrayList;
import java.util.List;

public final class ProgrammingBasics {
    private ProgrammingBasics() { }

    public static List<String> nonEmptyWords(String text) {
        List<String> words = new ArrayList<>();
        for (String word : text.trim().split("\\s+")) {
            if (!word.isBlank()) words.add(word);
        }
        return words;
    }

    public static void main(String[] args) {
        List<String> words = nonEmptyWords("signals and systems");
        System.out.println("count=" + words.size() + ", words=" + words);
    }
}
