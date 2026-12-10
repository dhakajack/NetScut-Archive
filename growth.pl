#growth.pl: data and routines for growth.cgi
#Copyright (C) 1999 by John J. Welch
#This program is free software; you can redistribute it and/or
#modify it under the terms of version 2 of the the GNU General Public
#License as published by the Free Software Foundation.  This program is
#distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
#without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#PARTICULAR PURPOSE.  See the GNU General Public License for more details.
#The GNU General Public license can be obtained from the Free Software
#Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
#USA.

# This function loads the ranges and constants for equations describing
# the normalized growth curves.  Each set is preceeded by a descriptor
# which is a concatenation of the measure, sex, and percentile.  Colon-
# separated values then follow on each line.  The first value is the
# maximum category value, for instance age.  This line describes the 
# curve from the preceeding value up to this value.  Minimum values 
# is 0 except for WFL  The next four numbers are the constant and
# first through third order coefficients a,b,c and d in cubic equations
# in units.  Units (such as months) are defined for each type of measure
# in %units.  The equation is of the form:
#
#  calculated value = a + b*units + c*units^2 + d*units^3
#

#Require dependent libraries
require ("temporal.pl");
require ("peds.pl");

sub InitializeGrowth
{
%units =
(
 "Length" => "cm",
 "Weight" => "kg",
 "WeightForLength" => "kg",
 "HC" => "cm"
);

%catunits =
(
 "Length" => "months",
 "Weight" => "months",
 "WeightForLength" => "cm",
 "HC" => "months"
);

%observed =
(
 "Length" => "length",
 "Weight" => "weight",
 "WeightForLength" => "weight",
 "HC" => "headcircumference"
);

$minWFL = 49;

return true;
}


sub LoadNCHSFelsData
{
%growthdata =
("LengthFemale3" =>      ["9:45.7829:3.67323:-0.237212:0.0077933",
                         "24:65.3091:1.29719:-0.0267922:0.000466",
                         "60:78.4609:0.769969:-0.0057907:0.0000299",
                         "132:100.071:0.46937:-0.0025593:0.0000298",
                         "156:131.726:0.56449:0.0038804:-0.0002117",
                         "192:144.582:0.384879:-0.0113642:0.0001323",
                         "216:149.882:0.0810578:0.0029247:-0.0000738"],

"LengthFemale50" =>     ["9:49.8644:3.93746:-0.262999:0.0088478",
			"24:70.4487:1.3535:-0.0241086:0.0003396",
			"54:84.4872:0.877385:-0.0085419:0.0000727",
			"132:105.083:0.561061:-0.0020022:0.0000171",
			"156:144.783:0.560961:0.0020009:-0.0001642",
			"192:157.128:0.3732:-0.0098243:0.0000982",
			"216:162.413:0.0477105:0.0007829:-0.0000218"],

"LengthFemale97" =>     ["9:53.9292:4.21102:-0.290055:0.0099537",
			"24:75.5903:1.4088:-0.0213041:0.0002101",
			"54:90.5784:0.973526:-0.0108372:0.00011",
			"132:112.999:0.620169:-0.0009413:0.0000046",
			"156:157.837:0.5576:0.0001392:-0.0001174",
			"192:169.676:0.361401:-0.0083141:0.0000649",
			"216:174.939:0.015085:-0.0013058:0.0000269"],

"LengthMale3" =>        ["9:46.1824:4.01257:-0.255449:0.0078997",
			"24:67.363:1.3341:-0.0421583:0.0010158",
			"138:79.6017:0.725005:-0.0039456:0.0000149",
			"168:133.056:0.406485:0.0011516:0.0000272",
			"204:147.022:0.549084:0.0036017:-0.0001626",
			"216:163.87:0.176161:-0.0139606:0.0002574"],

"LengthMale50" =>       ["9:50.4849:4.38155:-0.312088:0.0105514",
			"24:72.3318:1.32797:-0.027199:0.0004485",
			"138:85.5931:0.837795:-0.0053379:0.0000234",
			"168:146.374:0.532432:0.0026593:-0.0000599",
			"204:163.122:0.530131:-0.002736:-0.0000523",
			"216:176.222:0.129924:-0.0083808:0.0001434"],

"LengthMale97" =>       ["9:54.7862:4.7522:-0.368845:0.0132042",
			"24:77.3055:1.32163:-0.0123304:-0.0001137",
			"138:91.5767:0.950895:-0.0067335:0.0000319",
			"168:159.692:0.658332:0.0041671:-0.0001471",
			"204:179.222:0.511316:-0.0090677:0.0000578",
			"216:188.574:0.083111:-0.0028269:0.0000383"],

"WeightFemale3" =>      ["6:2.30235:0.545715:0.0131161:-0.002214",
			"18:5.57059:0.463994:-0.0267363:0.000773",
			"24:8.62425:0.156261:0.0010919:-0.0000898",
			"84:9.58878:0.162168:-0.0015879:0.0000142",
			"144:16.6639:0.124691:0.0009632:0.0000031",
			"192:28.2771:0.273485:0.0015167:-0.000037",
			"216:40.8042:0.163173:-0.0038148:0.0000316"],

"WeightFemale50" =>     ["6:3.22751:0.768817:-0.012413:-0.0008575",
			"18:7.20834:0.527256:-0.0278471:0.0007522",
			"24:10.8252:0.183875:-0.000768:0.0000071",
			"84:11.7963:0.219662:-0.0026279:0.0000293",
			"144:21.8409:0.220578:0.0026431:-0.0000142",
			"192:41.5319:0.384808:0.000094:-0.0000392",
			"216:55.8876:0.123101:-0.0055462:0.0000702"],

"WeightFemale97" =>     ["6:3.91945:1.15426:-0.0635733:0.0017658",
			"18:8.93781:0.582092:-0.0317886:0.0009303",
			"24:12.9529:0.221049:0.0017017:-0.0000907",
			"84:14.4385:0.322835:-0.0043837:0.000054",
			"144:29.6945:0.380152:0.0053389:-0.0000449",
			"192:62.0215:0.535709:-0.0027463:-0.0000206",
			"216:79.128:0.129558:-0.0057152:0.0000649"],

"WeightForLengthFemale3" =>  
			["55:2.60988:0.0630037:0.0115431:-0.0002316",
			"85:3.03896:0.276098:-0.0022693:0.0000201",
			"108:9.82301:0.194286:-0.0004578:0.0000538",
			"137:14.7037:0.258573:0.0032529:0.0000169"],

"WeightForLengthFemale50" => 
			["55:3.29545:0.103651:0.0119637:-0.0002558",
			"85:4.30208:0.364667:-0.0062945:0.0000836",
			"108:11.8341:0.212702:0.001229:0.0000202",
			"137:17.6216:0.301222:0.0026197:0.0001213"],

"WeightForLengthFemale97" => 
			["55:3.93902:0.201926:0.0074638:-0.0001782",
			"85:6.58206:0.36397:-0.0060986:0.0000885",
			"108:14.4026:0.237072:0.0018687:0.0000269",
			"137:21.1715:0.365772:0.003727:0.0003322"],

"WeightForLengthMale3" =>    
			["55:2.50836:0.0681768:0.0126871:-0.0002594",
			"80:2.88221:0.311757:-0.0033999:0.0000333",
			"115:9.07104:0.204144:-0.0009046:0.0000465",
			"145:17.1038:0.311893:0.0039831:-0.0000277"],

"WeightForLengthMale50" =>   ["55:3.14986:0.148592:0.0094768:-0.0002056",
			"80:4.3126:0.371447:-0.0063312:0.0000877",
			"115:11.0122:0.219333:0.0002466:0.0000313",
			"145:20.3336:0.351685:0.0035349:0.0001044"],

"WeightForLengthMale97" =>   
			["55:4.09354:0.188963:0.0087391:-0.0001934",
			"80:6.58687:0.352637:-0.0034583:0.0000293",
			"115:13.6997:0.234726:-0.0012581:0.000089",
			"145:24.1885:0.47362:0.0080837:0.0001033"],

"WeightMale3" =>        ["6:2.4974:0.462056:0.0481125:-0.0045889",
			"18:6.01058:0.5438:-0.0344885:0.0009736",
			"24:9.25227:0.136684:0.0005621:-0.0000236",
			"96:10.2271:0.110605:0.0005027:-0.0000036",
			"156:19.4677:0.127619:-0.0002664:0.0000234",
			"204:31.2284:0.34878:0.0039524:-0.0000675",
			"216:49.6166:0.261986:-0.0057606:0.0000334"],

"WeightMale50" =>       ["6:3.26804:1.08795:-0.0677657:0.0022657",
			"18:7.84554:0.51945:-0.026984:0.000738",
			"24:11.4685:0.190655:-0.0004155:-0.0000134",
			"96:12.3424:0.202445:-0.0011641:0.0000118",
			"156:25.2964:0.218676:0.0013895:0.0000071",
			"204:44.9515:0.462032:0.0026664:-0.000063",
			"216:66.3061:0.28261:-0.0064044:0.000062"],

"WeightMale97" =>	["6:4.20915:1.4591:-0.124212:0.005467", 
			"18:9.67299:0.558989:-0.0258067:0.0006445",
			"24:13.7784:0.218043:-0.0026054:0.0001068",
			"96:15.4874:0.219986:-0.0008413:0.000019",
			"156:34.0501:0.394048:0.0032588:-0.0000164",
			"204:65.8807:0.607904:0.0003054:-0.0000378",
			"216:91.5854:0.376078:-0.0051351:-0.0000178"],

"HCMale3" =>	["6:32.20747156:2.590623752:-0.250109978:0.011163834",
		 "18:41.15869227:0.795075944:-0.049174021:0.001313791",
		 "36:45.88875319:0.182423556:-0.001885675:-4.86E-05"],

"HCMale50" =>	["6:34.8464:2.5343:-0.23517:0.0101509",
		 "18:43.77865416:0.808520944:-0.05244909:0.001401712",
		 "36:48.35040047:0.155293812:-0.001984:-5.41E-06"],

"HCMale97" =>	["6:37.34622542:2.846554806:-0.312255222:0.015031703",
		 "18:46.43124964:0.722981733:-0.041693571:0.001061627",
		 "36:50.9376061:0.180921003:-0.003479321:2.32E-05"],

"HCFemale3" =>	["6:32.0671297:2.104529955:-0.166389187:0.006423781",
		 "18:40.09182984:0.801617802:-0.050760061:0.001380245",
		 "36:44.78689603:0.179663503:-0.001072643:-6.57E-05"],

"HCFemale50" =>	["6:34.2784:2.31574:-0.217437:0.00967981",
		 "18:42.43596139:0.751937853:-0.043203843:0.00108224",
		 "36:47.10793965:0.182551028:-0.004243816:4.15E-05"],

"HCFemale97" => ["6:35.98363335:2.83256662:-0.317522543:0.015496304",
		 "18:44.89540916:0.695884496:-0.038585326:0.000942221",
		 "36:49.31791882:0.176895163:-0.00466423:9.01E-05"]
);
return true;
}

sub RefValue
{
my ($cat,$measure,$sex,$percentile) = @_;
my ($konstant,$linear,$quadratic,$cubic);
my ($catmin) = 0;
if ($measure eq "WeightForLength")
   {if ($cat < $minWFL)
	{return("*Cannot calculate Weights for Length for lengths less
                 than $minWFL $catunits{$measure}.");}	
    $catmin = $minWFL;
    }
my ($thekey) = $measure.$sex.$percentile;
my ($catmax) = split /:/,$growthdata{$thekey}[$#{$growthdata{$thekey}}];
if ($cat > $catmax)
    {return("*Cannot calculate for values above $catmax
             $catunits{$measure}.");
    }

foreach $index (0..$#{$growthdata{$thekey}})
{
($catmax,$konstant,$linear,$quadratic,$cubic) 
  = split /:/,$growthdata{$thekey}[$index];
if ($cat <= $catmax){last;}
$catmin = $catmax;
}
$cat -= $catmin;
return($konstant + $cat*$linear + $quadratic*$cat**2 + $cubic*$cat**3);
}

sub Zscore
# This routine uses the 3rd and 97th percentiles to calculate a z-score
# around a median (50%ile) value.  The two tailed approach is used because
# of skew in the original values; the normalized curves for 3rd and 97th
# are based on averages of the standard deviations of the 75,90,95th and
# 5, 10th and 25th percentiles for those measures which were skewed.  This
# is better explained in:
#
# Dibley, MJ, et al.  1987.  Development of normalized curves for the
# international growth reference: historical and technical considerations

{
my ($cat,$measure,$sex,$observation,$fiftyile) = @_;
my ($Z);
if ($observation == $fiftyile){return 0;}
if ($observation > $fiftyile)
   {$Z=($fiftyile - $observation)/(&RefValue($cat,$measure,$sex,"97") -
    $fiftyile);}
else
   {$Z=($fiftyile - $observation)/($fiftyile - 
    &RefValue($cat,$measure,$sex,"3"));}
$Z *= -1.88;
return ($Z);
}

sub Zscore2Percentile
# The algorithm used here is adapted from:
# I.D. Hill.  1973.  Algorithm AS 66.  Applied Statistics 22:424
#
# In the original fortran version, constants (LTONE and UTZERO) were
# defined based on machine architecture to yield very precise values
# for areas in the extreme tails.  For anthropometry, such precision in
# the tails is overkill.  To simplifiy the routine, any value more than
# 12 stardard deviations below or above median are considered to be
# zero and 100%, respectively.

{
my ($zscore) = @_;
my ($Zabs,$Y,$PDF,$Q,$P);
$Zabs = abs($zscore);
if ($Zabs > 12.6){return (($zscore > 0)?100:0);}
$Y = 0.5*$zscore**2;
$PDF = exp(-$Y)*0.398942280385;
if ($Zabs > 1.28)
{
 $Q=$PDF/($Zabs - (3.8052E-8)+1.00000615302/($Zabs + (3.9806479E-4)   
    + 1.98615381364/($Zabs - 0.151679116635 + 5.29330324926 /
    ($Zabs + 4.8385912808 - 15.1508972451 / ($Zabs + 0.742380924027
    + 30.789933034 / ($Zabs + 3.99019417011))))));
}
else
{
 $Q=0.5 - $Zabs * (0.398942280444 - 0.399903438504 * $Y/
    ($Y + 5.75885480458 - 29.8213557808 / ($Y + 2.62433121679 +
    48.6959930692 / ($Y + 5.92885724438))));
}
if ($zscore < 0)
   {$P = $Q;}
else
   {$P = 1 - $Q;}
$P *= 100;
return ($P);
}

sub Relative2Median
{
my ($observation,$fiftyile) = @_;
my ($qualifier);
if ($observation == $fiftyile)  
   {$qualifier = "exactly equal to";}
elsif
   ($observation > $fiftyile)
   {$qualifier = &TrimZero($observation - $fiftyile)." $units{$measure}
                 above";}
else
   {$qualifier = &TrimZero($fiftyile - $observation)." $units{$measure}
		 below";}
return
   ("$qualifier the median (".&TrimZero($fiftyile)." $units{$measure})");
}


sub Rel2Median
{
my ($observation,$fiftyile) = @_;
return ($observation - $fiftyile);
}



sub FiftyForCat
{
my ($cat,$measure,$sex,$observation) = @_;
my ($catmin,$catmax,$fiftyile);
my ($thekey) = $measure.$sex."50"; 

($catmax) = split /:/,$growthdata{$thekey}[$#{$growthdata{$thekey}}];
if ($observation > &RefValue($catmax,$measure,$sex,"50"))
  {return("*The value is larger than the median (50th percentile) value at
            $catmax $catunits{$measure}");}
($measure eq "WeightForLength")?$catmin=$minWFL:$catmin=0;
if ($observation < &RefValue($catmin,$measure,$sex,"50"))
  {return("*The value is smaller than the median (50th percentile) value
            at $catmin $catunits{$measure}");} 
while (($catmax - $catmin) > .01)
{
$cat = $catmin + ($catmax - $catmin)/2;
$fiftyile = &RefValue($cat,$measure,$sex,"50");
if ($observation == $fiftyile){last;}
if ($observation < $fiftyile)
   {$catmax = $cat;}
else
   {$catmin = $cat;}
}
return($cat);
}

1;
