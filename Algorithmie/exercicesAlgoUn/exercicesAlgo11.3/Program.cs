namespace exercicesAlgo11._3
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int vingtAns = 0;
            int age = 0;

            for (int i = 0; i < 7; i++)
            {
                Console.WriteLine("Veuillez entrer votre age");
                age = int.Parse(Console.ReadLine());
                if (age < 20)
                {
                    vingtAns++;
                }
            }

            
            if (vingtAns == 7)
            {
                Console.WriteLine("Toutes les personnes ont moins de vingt ans");
            }
            else if (vingtAns == 0)
            {
                Console.WriteLine("Toutes les personnes ont plus de 20 ans");
            }
            else
            {
                Console.WriteLine("Il y a " + vingtAns + "personnes sous vingt ans");
            }
        }
    }
}
