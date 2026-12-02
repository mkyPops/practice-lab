// smart_pointer_patterns.cpp
// Demonstrates three core smart pointer idioms in modern C++:
//   1. std::unique_ptr for exclusive ownership and transfer via std::move.
//   2. std::shared_ptr for shared ownership with reference counting.
//   3. std::weak_ptr to break reference cycles between shared_ptrs
//      (classic parent/child graph problem).

#include <iostream>
#include <memory>
#include <string>
#include <vector>

// A simple resource type to show unique_ptr semantics.
struct Resource {
    std::string name;
    explicit Resource(std::string n) : name(std::move(n)) {
        std::cout << "Resource acquired: " << name << '\n';
    }
    ~Resource() { std::cout << "Resource released: " << name << '\n'; }
};

// Node participates in a parent/child graph. Children are owned via
// shared_ptr (a node may be referenced from multiple places), but the
// back-pointer to the parent uses weak_ptr to avoid a reference cycle
// that would otherwise leak both nodes.
struct Node {
    std::string id;
    std::weak_ptr<Node> parent;
    std::vector<std::shared_ptr<Node>> children;

    explicit Node(std::string id_) : id(std::move(id_)) {}
    ~Node() { std::cout << "Node destroyed: " << id << '\n'; }
};

std::unique_ptr<Resource> createResource(const std::string& name) {
    return std::make_unique<Resource>(name); // ownership returned to caller
}

void demonstrateUniquePtr() {
    std::unique_ptr<Resource> owner = createResource("Config");
    std::unique_ptr<Resource> newOwner = std::move(owner); // transfer ownership
    if (!owner) {
        std::cout << "Ownership transferred; original pointer is now null\n";
    }
    std::cout << "New owner holds: " << newOwner->name << '\n';
}

void demonstrateSharedPtr() {
    auto shared1 = std::make_shared<Resource>("SharedBuffer");
    {
        std::shared_ptr<Resource> shared2 = shared1; // ref count increases
        std::cout << "use_count after copy: " << shared1.use_count() << '\n';
    } // shared2 goes out of scope, ref count decreases
    std::cout << "use_count after inner scope: " << shared1.use_count() << '\n';
}

void demonstrateWeakPtrCycle() {
    auto parent = std::make_shared<Node>("parent");
    auto child = std::make_shared<Node>("child");

    parent->children.push_back(child);
    child->parent = parent; // weak reference: does not keep parent alive

    if (auto locked = child->parent.lock()) {
        std::cout << "Child's parent is: " << locked->id << '\n';
    }
    // When parent and child go out of scope here, both are destroyed
    // cleanly because the weak_ptr does not contribute to the cycle.
}

int main() {
    std::cout << "--- unique_ptr demo ---\n";
    demonstrateUniquePtr();

    std::cout << "\n--- shared_ptr demo ---\n";
    demonstrateSharedPtr();

    std::cout << "\n--- weak_ptr cycle prevention demo ---\n";
    demonstrateWeakPtrCycle();

    return 0;
}
