public class Node
{
    private int value; //value of THIS node
    private Node nextNode; //each one remembers the Node right next to it

    public Node(int v, Node nextNode)
    {
        this.value = v;
        this.nextNode = nextNode;
    }

    public String toString()
    {
        return "This node's value is " + value;
    }

    //getters
    public Node getNextNode()
    {
        return this.nextNode;
    }
    public int getValue()
    {
        return this.value;
    }

    //setters
    public void setValue(int v)
    {
        this.value = v;
    }
    public void setNextNodeTo(Node n)
    {
        this.nextNode = n;
    }
}