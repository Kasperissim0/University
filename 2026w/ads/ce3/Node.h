/* Part of 051024-1 ADS1
   University of Vienna
   Author: Sagar Kale.

   NOTE: THE MAIN PURPOSE OF THIS CODE IS DEMONSTRATION OF
   DATA STRUCTURE CONCEPTS. THIS CODE MAY NOT NECESSARILY SHOW BEST SOFTWARE
   ENGINEERING PRACTICES!
*/

#ifndef NODE_H
#define NODE_H

class Node {
  public:
    int data;
    Node *left;
    Node *right;
    Node *parent;
    int height;

    // Constructor
    Node(int value);
    ~Node();
    // Nodes own their children, so copying is not allowed.
    Node(const Node &) = delete;
    Node &operator=(const Node &) = delete;

    // Methods
    Node *search(int key);
    Node *insert(int key);
    void replace_self_in_parent_by(Node *replacement);
    Node *avl_insert(int key);
};

#endif
