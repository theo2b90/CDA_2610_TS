namespace ConsoleApp3
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int sommeS;
            int interetI;
            int anneeN;
            int valeurAcquiseParInteretsSimples;
            int valeurAcquiseParInteretsComposés;
            double interetCompose;

            Console.WriteLine("Donnez la somme sur votre compte");
            sommeS = int.Parse(Console.ReadLine());

            Console.WriteLine("Donnez le taux d'interet de votre banque");
            interetI = int.Parse(Console.ReadLine());

            Console.WriteLine("Donnez le nombre d'annees de placement");
            anneeN = int.Parse(Console.ReadLine());

            valeurAcquiseParInteretsSimples = sommeS * (1 + anneeN * interetI);

            for(int i = 0; anneeN > i; i++)
            {
                interetCompose *= 1 + interetI;
            }
            valeurAcquiseParInteretsComposés = sommeS * (1 + interetI) * anneeN;


        }
    }
}
l