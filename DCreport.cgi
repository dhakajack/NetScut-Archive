#!/usr/local/bin/perl
#Load subroutine libraries
require ("cgi-lib.pl");
require ("forms-welchjj.pl");
require("tables.pl");

#Load Resource File
&ReadConfig('discharge.rc');

#Parse the CGI information
&ReadParse(*input);

#Calculations
$dc_time="on ".&DateNormal(
$input{'Discharge Month'},
$input{'Discharge Day'},
$input{'Discharge Year'})." at ".&TimeNormal(
$input{'Discharge Hour'},
$input{'Discharge Minute'});

#General HTML response
print &PrintHeader;

print "<HTML><BODY>
<CENTER><B>ICN Discharge Summary</B></CENTER>
<P>
<PRE>";
&Pseudotable(
"left",30,"Name: ".$input{'First Name'}." ".$input{'Last Name'},
"",2,"",
"left",20,"MR #: ".$input{'MR Number'},
"left",36,"Date of Birth: ".
&DateNormal(
$input{'Birth Month'},
$input{'Birth Day'},
$input{'Birth Year'}));

print "\nDisposition: ";
if ($input{'Expired'})
  {print
   "Patient expired ".$dc_time.".  ";
   if ($input{'Autopsy'})
     {print "An ";}
   else
     {print "No ";}
   print "autopsy was performed.";
   }
else
  {print
   "Patient was discharged ";
   if ($input{'DC To'})
      {print "to ".$input{'DC To'}." ";}
   print $dc_time;
  }

print "
</PRE>
<P>
<B>Diagnoses</B>
<P>";
print "<PRE>";
&Pseudotable(
"left",6,"Active",
"",2,"",
"left",8,"Resolved",
"",2,"",
"left",36,"Diagnosis",
"",2,"",
"left",24,"Comment");
print "\n";

foreach $diagnosis (1..10)
{
if ($input{'Diagnosis '.$diagnosis}) 
  {
   if ($input{'Dx Activity '.$diagnosis} eq "A"){$activity= "YES";}
     else {$activity= "NO";}
   if ($input{'Dx Resolution '.$diagnosis} eq "R"){$resolution= "YES";}
     else {$resolution= "NO";}
  &Pseudotable(
  "left",6,$activity,
  "",2,"",
  "left",8,$resolution,
  "",2,"",
  "left",36,$input{'Diagnosis '.$diagnosis},
  "",2,"",
  "left",24,$input{'Dx Comment '.$diagnosis});
   }
}
print "</PRE>";
print "
<P>
<B>Final Examination</B>
<PRE>";
&Pseudotable(
"left",19,"Weight: ".$input{'Weight'}." grams",
"left",19, "Length: ".$input{'Length'}." cm",
"left",30,"Head Circumference: ".$input{'Head Circumference'}." cm");
&Pseudotable(
"left",19,"Temperature: ".$input{'Temperature'}." C",
"left",19,"Heart Rate: ".$input{'Heart Rate'}." per minute",
"left",30,"Respiratory Rate: ".$input{'Respiratory Rate'}." per
minute");

print"</PRE>
<P>
<PRE>";

foreach $PE (@PEItems)
{
if ($input{'PE Normal '.$PE} eq 'on') 
{$input{'PE Comment '.$PE} = "Normal.  ".$input{'PE Comment '.$PE}}
&Pseudotable(
"left",15,$PE,
"",2,"",
"left",63,$input{'PE Comment '.$PE});
}

if ($input{'PE Narrative'})
   {
   print "\nNarrative: ".$input{'PE Narrative'};
   }
print "</PRE><P>
<B>Laboratory Values</B>
<PRE>";

foreach $lab ("Hematocrit","Reticulocyte Count","Theophylline Level",
                   "Metabolic Screen","Sodium","Potassium","Chloride")
{
   if ($input{$lab})
   {
   if ($lab eq "Sodium" || $lab eq "Potassium" ||
       $lab eq "Chloride"){$labitem="Electrolytes";} 
   else {$labitem=$lab;}
   &Pseudotable("left",18,$lab,
                "",2,"",
                "right",5,$input{$lab},
                "",2,"",
		"left",17, &DateNormal(
                           $input{$labitem.' Month'},
                           $input{$labitem.' Day'},
                           $input{$labitem.' Year'}));
    }
}
print "</PRE>";

print "<P><B>Radiographic Procedures</B>";
print "<PRE>";
foreach $Radiographic_Procedure (@RadProcedures)
{
if ($input{$Radiographic_Procedure.' Result'})
   {
   &Pseudotable("left",19,$Radiographic_Procedure,
        "",2,"",
	"left",19,&DateNormal($input{$Radiographic_Procedure.' Month'},
                          $input{$Radiographic_Procedure.' Day'},
                          $input{$Radiographic_Procedure.' Year'}),
      	"",2,"",
	"left",38,$input{$Radiographic_Procedure.' Result'});
    $Radiographic_Procedures_Done="True";
    }
}

if ($Radiographic_Procedures_Done ne "True")
{print "No radiographic procedures performed.";}
    
print "
</PRE>
<P>
<B>Discharge Medications</B>
<PRE>";

foreach $count (1..10)
{
if ($input{'Medicine Name '.$count})
   {&Pseudotable("left",30,$input{'Medicine Name '.$count},
                 "",2,"",
                 "left",30,$input{'Medicine Dose '.$count});
   }
}

if ($input{'O2 Percent'})
 {print "\nOxygen requirement:".$input{'O2 Percent'}."%";}
 elsif ($input{'O2 Flow Rate'})
 {print "\nOxygen Requirement:".$input{'O2 Flow Rate'}." Liter per minute"
;}
print "</PRE>";

print "<B>Nutrition</B><PRE>";

if ($input{'Nutrition 1'} || $input{'Nutrition 3'})
   {
   &Pseudotable("left",15,"Feed",
                "",2,"",
		"left",7,"Kcal/Oz",
		"",2,"",
		"left,12,"Supplement",
		"",2,"",
		"left",5,"Route",
		"",2,"",
		"left",5,"Amount",
		"",2,"",
		"left",9,"Frequency");
   }
foreach $count (1..3)
{
if ($input{'Nutrition '.$count})
   {
   &Pseudotable("left",15,$input{'Nutrition '.$count},
		"",2,"",
		"left",7,$input{'Nutrition Kcal '.$count},
		"",2,"",
		"left",12,$input{'Nutrition Supplement '.$count},
		"",2,"",
		"left",5,$input{'Nutrition Route '.$count},
		"",2,"",
		"left",5,$input
                   .$input{'Nutrition Frequency '.$count}."</TD></TR>";
   }
}
print "</PRE>";

print "<P><B>Discharge Studies</B><PRE>";
&Pseudotable("left",13,"Study",
             "",2,"",
             "left",16,"Outcome",
             "",2,"",
             "left",19,"Date",
             "",2,"",
             "left",26,"Comment");
if ($input{'Apnea Outcome'} ne 'Not Necessary')
   {$date=&DateNormal($input{'Apnea Month'},
                      $input{'Apnea Day'},
                      $input{'Apnea Year'});
    }
else
    {$date="";}
&Pseudotable("left",13,$input{'Apnea'},
             "",2,"",
             "left",16,$input{'Apnea Outcome'},
	     "",2,"",
	     "left",19,$date,
             "",2,"",
	     "left",26,$input{'Apnea Comment'});
foreach $study (@Studies)
{
if ($input{$study.' Outcome'} ne 'Not Necessary')
   {$date=&DateNormal($input{$study.' Month'},
                      $input{$study.' Day'},
                      $input{$study.' Year'});
   }
else
   {$date="";}
&Pseudotable("left",13,$study,
             "",2,"",
	     "left",16,$input{$study.' Outcome'},
	     "",2,"",
	     "left",19,$date,
	     "",2,"",
	     "late",26,$input{$study.' Comment'});
}
print "</PRE>";

print"<P><B>Immunizations</B>";

print "<PRE>";
foreach $vaccination (@Vaccinations)
{
if ($input{$vaccination})
  {&Pseudotable("left",12,$vaccination,
		"",2,"",
                "left",19,&DateNormal($input{$vaccination.' Month'},
                               $input{$vaccination.' Day'},
                               $input{$vaccination.' Year'}),
                "",2,"",
		"left",43,$input{$vaccination.' Comment'});
  }
}
print "</PRE>";

print "<P><B>Referrals</B><PRE>";
foreach $referral (@Referral)
{
if ($input{$referral})
  {&Pseudotable("left",27,$referral,
		"",2,"",
                "left",19,&DateNormal($input{$referral.' Month'},
                               $input{$referral.' Day'},
                               $input{$referral.' Year'}),
                "",2,"",
		"left",30,$input{$referral.' Comment'});
  }
}
print "</PRE>";


print"<P><B>Follow-Up Appointments</B><PRE>";

foreach $counter (1..4)
{
if ($input{'Speciality '.$counter})
  {&Pseudotable("left",18,$input{'Speciality '.$counter},
	"",2,"",
 	"left",19,&DateNormal($input{'Speciality Date '.$counter.' Month'},
                      $input{'Speciality Date '.$counter.' Day'},
                      $input{'Speciality Date '.$counter.' Year'}));
   }
}
print "</PRE>";





print"
</BODY>
</HTML>";
