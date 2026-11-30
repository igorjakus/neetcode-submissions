class Solution {
public:
    TreeNode* invertTree(TreeNode* root) {
        if(root != nullptr) {
            swap(root->left, root->right);

            if(root->left != nullptr)
                root->left = invertTree(root->left);
            
            if(root->right != nullptr)
                root->right = invertTree(root->right);
        }
        return root;
    }
};