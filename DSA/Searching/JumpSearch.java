public class JumpSearch {
    public static void main(String[] args) {

        int[] arr = {10, 20, 30, 40, 50, 60, 70, 80};
        int target = 50;

        int n = arr.length;
        int step = (int) Math.sqrt(n);
        int prev = 0;

        while (arr[Math.min(step, n) - 1] < target) {
            prev = step;
            step += (int) Math.sqrt(n);

            if (prev >= n) {
                System.out.println("Element not found");
                return;
            }
        }

        while (arr[prev] < target) {
            prev++;

            if (prev == Math.min(step, n)) {
                System.out.println("Element not found");
                return;
            }
        }

        if (arr[prev] == target) {
            System.out.println("Element found at index: " + prev);
        } else {
            System.out.println("Element not found");
        }
    }
}
