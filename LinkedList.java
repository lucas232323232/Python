public class LinkedList
{
    private Node startNode;
    
    public LinkedList(Node startNode)
    {
        this.startNode = startNode;
    }

    public void addToEnd(Node n)
    {
        Node curr = startNode;
        while (curr.getNextNode() != null)
        {
            curr = curr.getNextNode();
        }
        //now to this point curr stores the last Node in the list
        curr.setNextNodeTo(n);
    }

    public void addToStart(Node n)
    {
        Node curr = startNode;
        startNode = n;
        startNode.setNextNodeTo(curr);
    }

    public String toString()
    {
        String message = startNode.toString();
        Node curr = startNode;
        while (curr.getNextNode() != null)
        {
            curr = curr.getNextNode();
            message += "\n"+curr.toString();
        }
        return message;

    }

    public static void main(String[] args) {
        Node start = new Node(5, null);
        LinkedList test = new LinkedList(start);
        Node add = new Node(7, null);
        Node add2 = new Node(9, null);
        //System.out.println(test);
        
        test.addToStart(add);
        test.addToStart(add2);
        System.out.println(test);
    }
    
}