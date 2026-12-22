import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public final class FileLineCount {
    private FileLineCount() { }
    public static long countLines(Path path) throws IOException {
        try (var lines = Files.lines(path)) { return lines.count(); }
    }
    public static void main(String[] args) {
        if (args.length != 1) { System.err.println("usage: FileLineCount PATH"); System.exit(2); }
        try { System.out.println(countLines(Path.of(args[0]))); }
        catch (IOException error) { System.err.println("cannot read input: " + error.getMessage()); System.exit(1); }
    }
}
