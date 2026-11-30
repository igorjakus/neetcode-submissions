class Solution {
public:
    int findRow(vector<vector<int>>& matrix, int target) {
        int low = 0;
        int high = matrix.size() - 1;

        while(low <= high) {
            int mid = (low + high) / 2;
            if(matrix[mid][0] > target) {
                high = mid - 1;
            }
            else if(matrix[mid].back() < target) {
                low = mid + 1;
            }
            else {
                return mid;
            }
        }
        return -1;
    }

    int binarySearch(vector<int>& row, int target) {
        int left = 0;
        int right = row.size() - 1;

        while(left <= right) {
            int mid = (left + right) / 2;
            if(row[mid] < target) {
                left = mid + 1;
            }
            else if(row[mid] > target) {
                right = mid - 1;
            }
            else {
                return mid;
            }
        }
        return -1;
    }

    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        // first search for valid row
        // then search for valid column
        int row = findRow(matrix, target);
        cout << row << endl;
        return row != -1 && binarySearch(matrix[row], target) != -1;
    }
};
