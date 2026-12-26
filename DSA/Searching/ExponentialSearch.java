public class ExponentialSearch {

    static int binarySearch(int[] arr, int left, int right, int target) {
        while (left <= right) {
            int mid = left + (right - left) / 2;

            if (arr[mid] == target) {
                return mid;
            }

            if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }

        return -1;
    }

    public static void main(String[] args) {

        int[] arr = {2, 4, 8, 16, 32, 64, 128, 256};
        int target = 64;

        int n = arr.length;

        if (arr[0] == target) {
            System.out.println("Element found at index: 0");
            return;
        }

        int i = 1;

        while (i < n && arr[i] <= target) {
            i = i * 2;
        }

        int result = binarySearch(arr, i / 2, Math.min(i, n - 1), target);

        if (result != -1) {
            System.out.println("Element found at index: " + result);
        } else {
            System.out.println("Element not found");
        }
    }
}
