namespace exercicesAlgo11._4
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Random rand = new Random();
            int nombreRandom = rand.Next(1, 101); ;
            double nombreChoisis;
            double min = 0;
            double max = 100;

            do
            {
                Console.WriteLine($"Choisissez un nombre entre {min} et {max}");
                nombreChoisis = double.Parse(Console.ReadLine());

                if(nombreChoisis > nombreRandom)
                {
                    max = nombreChoisis;
                }else if(nombreChoisis < nombreRandom)
                {
                    min = nombreChoisis;
                }
            } while (nombreChoisis != nombreRandom);
            Console.WriteLine("tu gagne");
        }
    }
}
