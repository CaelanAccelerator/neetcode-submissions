class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        deque<int> dq;
        vector<int> res;
        for (int i = 0; i < nums.size(); i++){
            while(!dq.empty() && nums[dq.front()] < nums[i]){
                dq.pop_front();
            }
            dq.push_front(i);
            if(i >= k - 1)
                res.push_back(nums[dq.back()]);
            if (dq.back() <= i - k + 1) {
                dq.pop_back();
            }
        }
        return res;
    }
};
