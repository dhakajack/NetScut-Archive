#!/export/home/welchjj/perl/perl
#Load subroutine libaries
push @INC,"/export/home/welchjj/perl/lib";

require("ReadConfig.pl");

&ReadConfig('Config.txt');

foreach $bozo (@Diagnosis)
{
print $bozo,"\n";
}
