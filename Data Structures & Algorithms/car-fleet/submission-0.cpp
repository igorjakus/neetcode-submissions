class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        vector<pair<int, double>> cars;

        for(int i = 0; i < position.size(); i++) {
            cars.push_back({position[i], finishTime(position[i], speed[i], target)});
        }
        sort(cars.begin(), cars.end(), [](auto& left, auto& right) { return left.first > right.first; });

        int fleets = 0;
        double maxTime = -1;

        for(const auto& car : cars) {
            if(car.second > maxTime) {
                maxTime = car.second;
                fleets++;
            }
        }

        return fleets;
    }
private:
    double finishTime(int position, int speed, int target) {
        return static_cast<double>(target - position) / speed;
    }
};