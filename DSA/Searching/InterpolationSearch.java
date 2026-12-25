public class InterpolationSearch {
    public static void main(String[] args) {
        int[] arr = {10, 20, 30, 40, 50, 60, 70, 80};
        int target = 60;
        int low = 0;
        int high = arr.length - 1;
        while (low <= high && target >= arr[low] && target <= arr[high]) {

            int pos = low + ((target - arr[low]) * (high - low))
                    / (arr[high] - arr[low]);

            if (arr[pos] == target) {
                System.out.println("Element found at index: " + pos);
                return;
            }

            if (arr[pos] < target) {
                low = pos + 1;
            } else {
                high = pos - 1;
            }
        }

        System.out.println("Element not found");
    }
}
