class DynamicArray {
    int capacity;
    int[] arr;
    int last_pointer = 0;
    public DynamicArray(int capacity) {
        this.capacity = capacity;
        this.arr = new int[capacity];
    }

    public int get(int i) {
       return this.arr[i];
    }

    public void set(int i, int n) {
        if(i<capacity){
            this.arr[i] = n;
        }
    }

    public void pushback(int n) {
        if(this.last_pointer<this.capacity){
            this.arr[this.last_pointer] = n;
            this.last_pointer++;
        }
        else{
            resize();
            pushback(n);
        }
    }

    public int popback() {
        this.last_pointer--;
        return this.arr[this.last_pointer];
    }

    private void resize() {
        int[] new_arr = new int[this.capacity*2];
        for(int i=0; i<this.capacity; i++){
            new_arr[i] = this.arr[i];
        }
        this.arr = new_arr;
        this.capacity = this.capacity*2;
    }

    public int getSize() {
        return this.last_pointer;
    }

    public int getCapacity() {
        return this.capacity;
    }
}
