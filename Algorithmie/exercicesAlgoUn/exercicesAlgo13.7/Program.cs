namespace exercicesAlgo13._7
{
    internal class Program
    {
        static void Main(string[] args)
        {
            string[] prenoms = { "alice", "bob", "charlie", "david", "eve", "frank", "grace" };
            int i = 0;
            int longueurTableau = prenoms.Length - 1;
            int mediane = 0;

            Console.WriteLine("Donnez le prenom à chercher :");
            string prenomAChercher = Console.ReadLine();

         
            char[] prenomAChercherChar = prenomAChercher.ToCharArray();

            do
            {
                mediane = (i + longueurTableau) / 2;

                if (prenoms[mediane][0] == prenomAChercherChar[0])
                {
                    Console.WriteLine("Le prénom est dans le tableau");
                    break; 
                }
                else if (prenoms[mediane][0] < prenomAChercherChar[0])
                {
                    i = mediane + 1;
                }
                else
                {
                    longueurTableau = mediane - 1; 
                }

            } while (i <= longueurTableau);
        }
    }
}
