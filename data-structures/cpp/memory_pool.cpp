// fixed_size_pool.cpp
//
// A fixed-size memory pool allocator intended for high-frequency
// allocation/deallocation of objects of a single type. Memory is
// carved out in large contiguous chunks and handed out in fixed-size
// blocks via an intrusive free list, avoiding heap fragmentation and
// the overhead of repeated malloc/free calls.

#include <cstddef>
#include <vector>
#include <new>
#include <cassert>
#include <iostream>

template <typename T, std::size_t BlockCount = 1024>
class FixedSizePool {
    union Slot {
        alignas(T) unsigned char storage[sizeof(T)];
        Slot* next;                // intrusive free-list pointer
    };

    std::vector<Slot*> chunks_;    // owns raw memory blocks for cleanup
    Slot* freeList_ = nullptr;

    void allocateChunk() {
        Slot* chunk = static_cast<Slot*>(::operator new(sizeof(Slot) * BlockCount));
        chunks_.push_back(chunk);
        // Thread the new slots into the free list.
        for (std::size_t i = 0; i < BlockCount - 1; ++i)
            chunk[i].next = &chunk[i + 1];
        chunk[BlockCount - 1].next = freeList_;
        freeList_ = chunk;
    }

public:
    FixedSizePool() { allocateChunk(); }

    ~FixedSizePool() {
        for (Slot* chunk : chunks_)
            ::operator delete(chunk);
    }

    FixedSizePool(const FixedSizePool&) = delete;
    FixedSizePool& operator=(const FixedSizePool&) = delete;

    // Acquire raw memory for one T (does not construct it).
    T* allocate() {
        if (!freeList_)
            allocateChunk();
        Slot* slot = freeList_;
        freeList_ = freeList_->next;
        return reinterpret_cast<T*>(slot);
    }

    // Return raw memory to the pool (does not destroy it).
    void deallocate(T* ptr) {
        Slot* slot = reinterpret_cast<Slot*>(ptr);
        slot->next = freeList_;
        freeList_ = slot;
    }

    template <typename... Args>
    T* construct(Args&&... args) {
        T* ptr = allocate();
        return new (ptr) T(std::forward<Args>(args)...);
    }

    void destroy(T* ptr) {
        ptr->~T();
        deallocate(ptr);
    }
};

struct Particle {
    float x, y, z;
    Particle(float a, float b, float c) : x(a), y(b), z(c) {}
};

int main() {
    FixedSizePool<Particle, 8> pool;

    std::vector<Particle*> particles;
    for (int i = 0; i < 20; ++i)
        particles.push_back(pool.construct(float(i), float(i) * 2, float(i) * 3));

    for (auto* p : particles)
        std::cout << p->x << ' ' << p->y << ' ' << p->z << '\n';

    for (auto* p : particles)
        pool.destroy(p);

    return 0;
}
