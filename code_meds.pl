#code_meds.pl: routines and data used in code_meds.cgi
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

#############################code_meds.pl######################
# This subroutine is explicitly hard-coded in order to minimize
# possible errors introduced by erroneous or malicious editing 
# of an external data file.  These formulas should be edited 
# when clinical practice parameters change.  At that time, the
# computer code should be reviewed by several parties before 
# being implemented.
###############################################################

require("peds.pl");

sub DrugQuantity
{
my ($kg,$drugname)=@_;
my $dose;
$dose = $kg*$drugdata{$drugname}[0];
if ($dose < $drugdata{$drugname}[1]) 
   {$dose = $drugdata{$drugname}[1]}
if ($dose > $drugdata{$drugname}[2] && 
            $drugdata{$drugname}[2] > 0)
   {$dose = $drugdata{$drugname}[2]}
$dose=$dose/$drugdata{$drugname}[3];
print &TrimZero($dose)." mL";  
return ();
}

sub DripQuantity
{
my ($kg,$drugname)=@_;
print &TrimZero($kg*$dripdata{$drugname});
return ();
}

sub RuleOf50Kg
{
my ($kg)=@_;
if ($kg > 50) 
{$kg = 50;
 print "<P><B>For patients with a weight greater than 50 kg, a weight of
50
 kg is used in the following calculations</B>";
}
return ($kg); 
}
 
sub CodeMeds
{
my ($kg,$days) = @_;

#drug, dose (mg/kg), min dose (mg), max dose (mg), strength (mg/ml)
#A negative number indicates that there is no maximum value

%drugdata =
("adenosine" =>           [0.1,0.1,12,3],
 "atropine_child" =>      [0.02,0.1,0.5,0.1],
 "atropine_adolescent" => [0.02,0.1,1,0.1],
 "bretylium" =>           [5,0,-1 ,50],
 "cacl2" =>               [25,0,1000,100],
 "dextrose" =>            [500,0,-1,250],
 "epinephrine_iv" =>      [0.01,0,-1,0.1],
 "epinephrine_et" =>      [0.1,0,-1,1],
 "lidocaine" =>           [1,0,$kg*5,20],
 "narcan_prek" =>         [0.1,0,2,0.4],
 "narcan_postk" =>        [0.1,2,2,0.4],
 "bicarb_neonate" =>      [84,0,-1,42],
 "bicarb_kid" =>	  [84,0,-1,84]);
 
print "<STYLE TYPE='text/css'>TD {font-size: small;}</STYLE>";
print "<H2>Code Meds for a ".&Days2YRMOWKDA($days)."
        old with a weight of ".&TrimZero($kg,4,1)." kg</H2>";
$kg = &RuleOf50Kg($kg); 
print "<P>Be sure to check stock concentration of drugs and adjust
calculations accordingly.";
print "<P><TABLE width=100% border=1>";
print
"<TR><TD>Drug</TD><TD>Dosage</TD><TD>Stock</TD><TD>Quantity</TD>
<TD>Remark</TD></TR>";
print "<TR><TD>Adenosine</TD><TD>0.1 to 0.2
mg/kg</TD><TD>3 mg/mL</TD><TD>";
&DrugQuantity($kg,adenosine);
print "</TD><TD>Give rapid bolus (extremely short half-life, about 10
seconds).  Maximum single dose is 12 mg.</TD></TR>";
print "<TR><TD>Atropine Sulfate</TD><TD>0.02 mg/kg</TD><TD>0.1
mg/mL</TD><TD>";
#pick age 12 yr or 4383 days as adolescence
if ($days < 4384) {&DrugQuantity($kg,atropine_child);}
else              {&DrugQuantity($kg,atropine_adolescent);}
print "</TD><TD>May repeat dose after 5 min. for a maximum
<strong>total</strong> dose of 1 mg for child, and 2 mg for
adolescent.
Minimum <strong>single</strong> dose: 0.1 mg.  Maximum
<strong>single</strong> dose in
child
is 0.5 mg, and maximum <strong>single</strong> dose in adolescent is 1
mg</TD></TR>";
print "<TR><TD>Bretylium</TD><TD>5 mg/kg</TD><TD>50 mg/mL</TD><TD>";
&DrugQuantity($kg,bretylium);
print "</TD><TD>If ventricular fibrillation persists after an
additional defibrillation attempt, 10 mg/kg (i.e., ";
print &TrimZero(10*$kg);
print " mg) dose may be given</TD></TR>";
print "<TR><TD>Calcium Chloride</TD><TD>25 mg/kg</TD><TD>100 
mg/mL</TD><TD>";
&DrugQuantity($kg,cacl2);
print "</TD><TD>In a code, may give IVP slowly (100 mg/min).
Repeat once after 10 min.  Do not figure a dose based on
elemental Ca.  Maximum dose is 1 gram</TD></TR>";
print "<TR><TD>25% Dextrose</TD><TD nowrap>500 to 1000
mg/kg</TD><TD>500 mg/mL</TD><TD>";
&DrugQuantity($kg,dextrose);
print "</TD><TD>Dilute D<sub>50</sub> 1:1 to
make D<sub>25</sub>.  A maximum concentration of D<sub>12.5</sub>
should be infused via a PIV.  D<sub>50</sub>must be diluted
with sterile water.</TD></TR>";
print "<TR><TD><sup>
<A HREF='#ETinstillation'>*</A></sup>Epinephrine<BR><strong>First
Dose</strong></TD><TD>
IV: 0.01 mg/kg<HR>
ET: 0.1 mg/kg</TD><TD>IV: 0.1 mg/mL<BR> (1:10000)<HR>
ET: 1 mg/mL <BR>(1:1000)</TD><TD>";
&DrugQuantity($kg,epinephrine_iv);
print "<HR>";
&DrugQuantity($kg,epinephrine_et);
print "</TD><TD>Subsequent doses for asystolic or pulseless arrest, given
IV, IO, ET:  0.1 mg/kg (i.e., ";

print &TrimZero(0.1*$kg);
print " mL of 1:1000).  Repeat q 3 to 5 minutes.  IV/IO doses as high as 0.2
mg/kg (i.e., ";
print &TrimZero($kg*0.2);
print " mL of 1:1000) may be effective</TD></TR>";
print "<TR><TD nowrap>Lidocaine Bolus</TD><TD>1 mg/kg</TD><TD nowrap>20
mg/mL (i.e., 2%)</TD><TD>";
&DrugQuantity($kg,lidocaine);
print "</TD><TD>Max. total dose 5 mg/kg (i.e., ";
print &TrimZero(5*$kg);
print " mg).</TD></TR>";
print "<TR><TD><sup>
<A HREF='#ETinstillation'>*</A></sup>Narcan</TD><TD>&lt; 5 yr or &lt;20
kg:<BR>
0.1 mg/kg<HR>
Otherwise:<BR>2 mg</TD><TD>0.4 mg/mL</TD><TD>";
if ($days < 1827 || $kg < 20) {&DrugQuantity($kg,narcan_prek);}
else             	      {&DrugQuantity($kg,narcan_postk);}
print "</TD><TD>Max single dose 2 mg</TD></TR>";
print "<TR><TD>Sodium Bicarb<BR>
(NaHCO<sub>3</sub>)</TD><TD>1 mEq/kg</TD><TD>";
if ($days < 91){print "0.5 mEq/mL (4.2%)";} else {print "1 mEq/mL
(8.4%)";} 
print "</TD><TD>";
if ($days < 91) {&DrugQuantity($kg,bicarb_neonate);}
else            {&DrugQuantity($kg,bicarb_kid);}
print "</TD><TD>Infuse slowly and only if ventillation is
adequate.  If patient is less than 3 months of age, infuse 0.5 
mEq/mL (4.2%) solution, otherwise, 1 mEq/mL (8.4%).</TD></TR>";
print "<TR><TD colspan=5></TD></TR>";

print "<TR><TD>Cardioversion</TD><TD>0.5 J/kg</TD><TD></TD><TD>";
print &TrimZero(0.5*$kg);
print " Joules</TD><TD>May increase to 1 J/kg (i.e, ";
print &TrimZero(1*$kg);
print " Joules) if 0.5 J/kg not effective</TD></TR>";
print "<TR><TD>Cardioshock</TD><TD>2 J/kg</TD><TD></TD><TD>";
printf &TrimZero(2*$kg);
print " Joules</TD><TD>May increase to 4 J/kg, (i.e., ";

print &TrimZero(4*$kg);
print " Joules) if 2 J/kg not effective</TD></TR>";
print "</TABLE>";
print "<A NAME='ETinstillation'></A><sup>*</sup> For endotracheal (ET)
instillation, dilute medication with normal saline to a volume of 3 to 5
mL and follow with several positive pressure ventillations.";
print "<STYLE TYPE='text/css'>TD {font-size:medium}</STYLE>";
return;
}

sub DripCodeMeds
{
my ($kg,$days) = @_;

# Per the rule of 6's, the following conversion factors should be
# multiplied by the weight in kilograms to yield the number of 
# milligrams of drug to be added to 50 cc of solution to yield 
# 0.1, 1 or 10 mcg/kg/min/cc/hour drip rates, as appropriate.

%dripdata =
("amrinone" => 3,
 "dobutamine" => 3,
 "dopamine" => 3,
 "epinephrine" => 0.3,
 "isoproterenol" => 0.3,
 "lidocaine" => 30,
 "nitroprusside" => 3,
 "norepinephrine" => 0.3,
 "prostaglandin" => 0.3);

print "<H2>Infusion Medications for a ".&Days2YRMOWKDA($days)." old
       with a weight of ".&TrimZero($kg,4,1)." kg</H2>";
$kg = &RuleOf50Kg($kg);
print "<P>These solutions are made in 50 cc total volume, for other volumes,
adjust accordingly.";
print "<STYLE TYPE='text/css'>TD {font-size: small;}</STYLE>";
print "<P><TABLE width=100% border=1>";
print
"<TR><TD>Drug</TD><TD>Dosage</TD><TD>To 
Deliver</TD><TD># mg per 50 cc</TD></TR>";
print "<TR><TD>Amrinone</TD><TD>5 to 10 mcg/kg/min</TD><TD>1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,amrinone);
print "</TD></TR>";
print "<TR><TD>Dobutamine</TD><TD>5 to 10 mcg/kg/min</TD><TD>1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,dobutamine);
print "</TD></TR>";
print "<TR><TD>Dopamine</TD><TD>5 to 10 mcg/kg/min</TD><TD>1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,dopamine);
print "</TD></TR>";
print "<TR><TD>Epinephrine</TD><TD>0.1 to 1 mcg/kg/min</TD><TD>0.1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,epinephrine);
print "</TD></TR>";
print "<TR><TD>Isoproterenol</TD><TD>0.02 to 0.2 mcg/kg/min</TD><TD>0.1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,isoproterenol);
print "</TD></TR>";
print "<TR><TD>Lidocaine</TD><TD>20 to 50 mcg/kg/min</TD><TD>10
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,lidocaine);
print "</TD></TR>";
print "<TR><TD>Nitroprusside</TD><TD>0.5 to 3 mcg/kg/min</TD><TD>1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,nitroprusside);
print "</TD></TR>";
print "<TR><TD>Norepinephrine</TD><TD>0.1 to 1 mcg/kg/min</TD><TD>0.1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,norepinephrine);
print "</TD></TR>";
print "<TR><TD>Prostaglandin</TD><TD>0.05 to 0.15 mcg/kg/min</TD><TD>0.1
mcg/kg/min = 1 mL/hr</TD><TD>";
&DripQuantity($kg,prostaglandin);
print "</TD></TR>";
print "</TABLE>";
print " Reference: Chameldes, L, and Hazinski, MF.  Eds.  <U>Textbook of
Pediatric Advanced Life Support</U>.  American Heart Association, 1994.";
print "<STYLE TYPE='text/css'>TD {font-size:medium}</STYLE>";
return ;
}
1;
  
