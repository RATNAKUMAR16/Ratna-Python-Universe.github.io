import java.util.Arrays;

public final class ArrayAlgorithms {
    private ArrayAlgorithms() { }
    public static int binarySearch(int[] sorted, int target) {
        int low = 0, high = sorted.length - 1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (sorted[middle] == target) return middle;
            if (sorted[middle] < target) low = middle + 1; else high = middle - 1;
        }
        return -1;
    }
    public static void insertionSort(int[] values) {
        for (int i = 1; i < values.length; i++) {
            int value = values[i], j = i - 1;
            while (j >= 0 && values[j] > value) { values[j + 1] = values[j]; j--; }
            values[j + 1] = value;
        }
    }
    public static void main(String[] args) {
        int[] values = {5, 2, 4}; insertionSort(values);
        System.out.println(Arrays.toString(values) + "; index of 4=" + binarySearch(values, 4));
    }
}
