/* Part of 051024-1 ADS1
   University of Vienna
   Author: Sagar Kale.

   NOTE: THE MAIN PURPOSE OF THIS CODE IS DEMONSTRATION OF
   DATA STRUCTURE CONCEPTS. THIS CODE MAY NOT NECESSARILY SHOW BEST SOFTWARE
   ENGINEERING PRACTICES!
*/

#include "Node.h"

// Constructor
Node::Node(int value) : data{value}, left{nullptr}, right{nullptr}, parent{nullptr}, height{0} {}

Node::~Node() {
    delete left;
    delete right;
}

// Search for a node with the given key
Node *Node::search(int key) {
    // Begin: Answer to Question
    auto current = this; // while (current->parent) current = current->parent;

    while (current && current->data != key) {
        if      (key > current->data) current = current->right;
        else if (key < current->data) current = current->left;
    }
    return current;
    // End: Answer to Question
}

// Insert a key into the tree
Node *Node::insert(int key) {
    // Begin: Answer to Question
    auto current = this; // while (current->parent) current = current->parent;
    auto newNode = new Node(key); 
    
    while (current) {
        if      (key > current->data) {
            if (auto next = current->right; next) current = next;
            else {
                current->right = newNode;
                break;
            }
        }
        else if (key < current->data) {
            if (auto next = current->left; next)  current = next;
            else {
                current->left = newNode;
                break;
            }
        }
        else { // currend->data = key
            delete newNode;
            return current;
        }
    }
    return newNode->parent = current, newNode;
    // End: Answer to Question
}

void Node::replace_self_in_parent_by(Node *replacement) {
    if (parent != nullptr) {
        if (parent->left == this)
            parent->left = replacement;
        else
            parent->right = replacement;
    }

    if (replacement != nullptr)
        replacement->parent = parent;
}

int get_height(Node *node) {
    if (node == nullptr)
        return -1;
    return node->height;
}

void update_height(Node *node) {
    int left_height = get_height(node->left);
    int right_height = get_height(node->right);

    node->height = (left_height > right_height ? left_height : right_height) + 1;
}

bool node_has_imbalance(Node *node) {
    if (node == nullptr)
        return false;

    int diff = get_height(node->left) - get_height(node->right);
    return diff > 1 || diff < -1;
}

bool node_is_right_heavy(Node *node) {
    if (node == nullptr)
        return false;

    return get_height(node->right) > get_height(node->left);
}

bool node_is_left_heavy(Node *node) {
    if (node == nullptr)
        return false;

    return get_height(node->left) > get_height(node->right);
}

Node *rotate_left(Node *node) {
    // Begin: Answer to Question
    auto partner = node->right;

    node->replace_self_in_parent_by(partner);
    node->right = partner->left;
    if (auto child = node->right; child) child->parent = node;
    partner->left = node;
    update_height(node); update_height(partner);
    return node->parent = partner;
    // End: Answer to Question
}

Node *rotate_right(Node *node) {
    // Begin: Answer to Question
    auto partner = node->left;

    node->replace_self_in_parent_by(partner);
    node->left = partner->right;
    if (auto child = node->left; child) child->parent = node;
    partner->right = node;
    update_height(node); update_height(partner);
    return node->parent = partner;
    // End: Answer to Question
}

Node *rebalance_and_update_heights(Node *node) {
    // Begin: Answer to Question
    while (node) { // walk up from the inserted node
        update_height(node);
        if (node_has_imbalance(node)) { // unbalanced node detected
            if (node_is_right_heavy(node)) { // RX Case
                if (auto child = node->right; node_is_left_heavy(child)) rotate_right(child); // transform RL -> RR
                 rotate_left(node); // balance RR with rotation
            }
            else if (node_is_left_heavy(node)) { // LX Case
                if (auto child = node->left; node_is_right_heavy(child)) rotate_left(child); // transform LR -> LL
                rotate_right(node); // balance LL with rotation
            }
            else return nullptr; // shouldn't be possible
        }
        if (auto parent = node->parent; parent) node = parent; // keep moving up
        else                                            return node; // reached the root
    } 
    return node; // if empty node was passed, return it
    // End: Answer to Question
}

// AVL Tree Insert
Node *Node::avl_insert(int key) { return rebalance_and_update_heights(insert(key)); }
