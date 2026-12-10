#!/export/home/welchjj/perl/perl

sub Date2k
{
local ($prefix)=@_;
return join(' ',$query->textfield(-name=>$prefix.'Mo',-size=>2,-maxlength=>2),"\n",
			$query->textfield(-name=>$prefix.'Day',-size=>2,-maxlength=>2),"\n",
			$query->textfield(-name=>$prefix.'Year',-size=>4,-maxlength=>4),"\n");
}

sub TimeMilitary
{
local ($prefix)=@_;
return join(' ',$query->textfield(-name=>$prefix.'Hour',-size=>2,-maxlength=>2),"\n",
			$query->textfield(-name=>$prefix.'Minute',-size=>2,-maxlength=>2),"\n");
}

#Load subroutine libaries
push @INC,"/export/home/welchjj/perl/lib";
require("cgi-lib.pl");
require("forms-welchjj.pl");
use CGI;
$query=new CGI;

#Define Constants
@DischargeStudyOutcomes=("Not Necessary","To Be Scheduled","Necessary and Scheduled",
"Results Suspect","Results Normal","Results Abnormal");
@ApneaStudies=("Apnea Study","Pneumogram","Polysomnogram","4-Channel","5-Channel",
"Trend");
@PEItems=(General,Head,Eyes,Ears,Nose,"Mouth/Throat","Chest/Lungs",Heart,Abdomen,Extremities,
Spine,Anus,GU,Neuro,Skin,Other);
@RadProcedures=("Head Ultrasound","Chest X-ray","Other Radiographic Procedure");
@Route=("","PO","NG","JG","GT","JT");
@Referral=("Home Health Care", "Visiting Nurse Agency", 
"Occupational or Physical Therapist", "Social Worker", "Respiratory Therapist",
"Oxygen Equipment Therapist", "Monitor Therapist", "Parent Support Group");
@Vaccinations=(DTP,DT,"Hepatitis B",Polio,Respigam,Other);
@Studies=(Vision, Hearing, Developmental, Neuro);

#Load Configuration Files
@DX=&LoadList("diagnosis.txt");
@Nutrition=&LoadList("nutrition.txt");
@Supplement=&LoadList("supplement.txt");

#Generate Standard HTML headers
print $query->header;
print $query->start_html('CCN Discharge Summary','welchjj@gucfm.georgetown.edu',,'BGCOLOR=#000000');
print $query->h1('NICU Discharge Summary');

#Generate Form
print $query->startform('post','perltest.cgi'),
"<TABLE WIDTH=100%><!-- BEGIN MAIN TABLE -->\n",
"<TR><TD><HR><B>Identification:</B><TABLE WIDTH=100%><!-- BEGIN IDENTIFICATION -->\n",
$query->TR($query->td('Last Name'),$query->td('First Name'),
     $query->td('Med. Rec. #'),$query->td('DOB')),"\n",
$query->TR($query->td($query->textfield(-name=>'Last', -size=>20, -maxlength=>20)),"\n",
	$query->td($query->textfield(-name=>'First', -size=>20, -maxlength=>20)),"\n",
	$query->td($query->textfield(-name=>'MRNumber', -size=>20, -maxlength=>20)),"\n",
	$query->td(&Date2k('Birth')),"\n"),
$query->TR($query->td('D/C to'),$query->td('D/C Date'),$query->td('D/C time'),$query->td()),"\n",
$query->TR($query->td($query->textfield(-name=>'DCTo',-size=>20,-maxlength=>80)),"\n",
	$query->td(&Date2k('Discharge')),
	$query->td(&TimeMilitary('Discharge')),"\n",
	$query->td($query->checkbox(-name=>'Autopsy'))),"\n",
"</TABLE><!-- END IDENTIFICATION -->\n",
"</TD></TR><TR><TD><HR><B>Diagnoses:</B><TABLE><!-- BEGIN DIAGNOSES -->\n",
"<TR><TD>Activity</TD><TD>Diagnosis</TD><TD>Status</TD><TD>Comment</TD></TR>\n";

#Load the list of diagnoses and generate drop down boxes
@DX=&LoadList("diagnosis.txt");
foreach $DxIndex (1..10)
{
print "<!-- DX#".$DxIndex." -->\n";
print $query->TR($query->td($query->radio_group
	(-name=>'Activity'.$DxIndex,-values=>['A','I'],-default=>'-')),"\n",
   $query->td($query->popup_menu(-name=>'Dx'.$DxIndex,-values=>\@DX)),"\n",
   $query->td($query->radio_group
	(-name=>'DispositionDx'.$DxIndex,-values=>['C','R'],-default=>'-')),"\n",
   $query->td($query->textfield(-name=>'CommentDx'.$DxIndex,-size=>30,-maxlength=>60))),"\n";
}

print "</TABLE></TD></TR><!-- END DIAGNOSES -->\n",
"<TR><TD><HR><B>Growth Parameters and Vital Signs</B>\n",
"<TABLE width=100%><!-- BEGIN GROWTH PARAMETERS AND VITALS-->\n",
"<TR><TD>Weight (kg)</TD><TD>Length (cm)</TD><TD>H.C. (cm)</TD>
<TD>Temp C</TD><TD>HR</TD><TD>RR</TD></TR>\n",
$query->TR($query->td($query->textfield(-name=>'Weight',-size=>5,-maxlength=>5)),"\n",
	$query->td($query->textfield(-name=>'Length',-size=>4,-maxlength=>4)),"\n",
	$query->td($query->textfield(-name=>'HeadCircumference',-size=>4,-maxlength=>4)),"\n",
	$query->td($query->textfield(-name=>'Temperature',-size=>5,-maxlength=>5)),"\n",
	$query->td($query->textfield(-name=>'HeartRate',-size=>3,-maxlength=>3)),"\n",
	$query->td($query->textfield(-name=>'Respiration',-size=>3,-maxlength=>3))),"\n";

print<<"PRINTLABEL";
<TR><TD colspan=4></TD><TD>Systolic</TD><TD>Diastolic</TD><TD></TD></TR>
<TR><TD colspan=4></TD>
<TD><INPUT type=text size=3 maxlength=3 name=Systolic_BP> mmHg</TD>
<TD><INPUT type=text size=3 maxlength=3 name=Diastolic_BP> mmHg</TD><TD></TD></TR>
</TABLE></TD></TR><!-- END GROWTH PARAMETERS AND VITALS -->
<TR><TD><HR><B>Physical Exam</B><TABLE><!-- BEGIN PHYSICAL EXAM -->
PRINTLABEL
#Generate Physical Exam Check List
foreach $PE (@PEItems)
{
print $query->TR(
	$query->td($PE,":"),
	$query->td($query->checkbox(-name=>$PE.'PENormal',-label=>'Normal')),
	$query->td($query->textfield(-name=>$PE.'PEComment',-size=>50,-maxlength=>256))),"\n";
}
#End Check List
print<<"PRINTLABEL";
<TR><TD colspan=3>Narrative:</TD></TR>
<TR><TD colspan=3><textarea rows=5 cols=80 name=Narrative_PE></textarea></TD></TR>
</TABLE></TD></TR><!-- END PHYSICAL EXAM -->
<TR><TD><HR><B>Most Recent Laboratory Data</B><TABLE width=100%><!-- LABS-->
<TR><TD>Hct</TD><TD>Retic</TD><TD>Theo</TD><TD>PKU</TD>
<TD>[Na]</TD><TD>[K]</TD><TD>[Cl]</TD></TR>
PRINTLABEL

print $query->TR(
	$query->td($query->textfield(-name=>'Hematocrit',-size=>4,-maxlength=>4)),"\n",
	$query->td($query->textfield(-name=>'Recticulocytes',-size=>4,-maxlength=>4)),"\n",
	$query->td($query->textfield(-name=>'Theophylline',-size=>4,-maxlength=>4)),"\n",
	$query->td($query->popup_menu(-name=>'PKU',-values=>['Pending','Normal','Abnormal'])),"\n",
	$query->td($query->textfield(-name=>'Sodium',-size=>5,-maxlength=>5)),"\n",
	$query->td($query->textfield(-name=>'Potassium',-size=>5,-maxlength=>5)),"\n",
	$query->td($query->textfield(-name=>'Chloride',-size=>5,-maxlength=>5))),"\n",

"<TR><TD>Date</TD><TD>Date</TD><TD>Date</TD><TD>Date</TD><TD colspan=3>Date</TD></TR>\n",
"<TR>",$query->td(&Date2k('Hct')),"\n",
$query->td(&Date2k('Retic')),"\n",
$query->td(&Date2k('Theo')),"\n",
$query->td(&Date2k('PKU')),"\n",
"<TD colspan=3>",&Date2k('Lytes'),"</TD></TR>\n",
"<TR><TD colspan=7><BR>Other:",
$query->textfield(-name=>'LabsOther',-size=>80,-maxlength=>256),
"</TD></TR>\n",
"</TABLE></TD></TR><!-- END LABS -->\n",
"<TR><TD><HR><B>Radiographic Procedures</B><TABLE ALIGN=LEFT><!-- BEGIN RAD PROCEDURES -->\n",
"<TR><TD>Procedure:</TD><TD>Date:</TD><TD>Decription:</TD></TR>\n";

foreach $radproc (@RadProcedures)
{
print $query->TR($query->td($radproc),
	$query->td(&Date2k($radproc)),
	$query->td($query->textfield(-name=>$radproc.'Result',-size=>60,-maxlength=>256)));
}


print<<"PRINTLABEL";
</TABLE></TD></TR><!-- END RAD PROCEDURES-->
<TR><TD><HR><B>Discharge Medications</B><TABLE WIDTH=100%> <!-- BEGIN DC MEDS -->
<TR><TD>Medication</TD><TD>Dose</TD><TD>Medication</TD><TD>Dose</TD></TR>
PRINTLABEL

# Generate Medication Summary
foreach $count (1..10)
{
$odd=$count%2;
if ($odd) {print "<TR>";}
print $query->td($query->textfield(-name=>'Med'.$count,-size=>20,-maxlength=>30)),"\n",
	$query->td($query->textfield(-name=>'MedDose'.$count, -size=>20, -maxlength=>30)),"\n";
if (!$odd) {print "</TR>";}
}

print "<TR><TD colspan=3>FiO<sub>2</sub> at",
	$query->textfield(-name=>'O2Percent',-size=>3,-maxlength=>3),
	"% or flow rate of",
	$query->textfield(-name=>'O2FlowRate',-size=>3,-maxlength=>3),
	"Liters per Minute",
	"</TD></TR></TABLE></TD></TR><!-- END DC MEDS -->\n",
	"<TR><TD><HR><B>Nutrition At Discharge Facility</B><TABLE WIDTH=100% ALIGN=LEFT><!-- BEGIN NUTRITION -->\n",
	"<TR><TD>Type</TD><TD>Kcal/Oz</TD><TD>Additive</TD><TD>Route</TD>",
	"<TD>Amount</TD><TD>Frequency</TD></TR>\n";

#Generate Nutrition Drop Boxes
foreach $NutritionIndex (1..2)
{
print $query->TR(
$query->td($query->popup_menu(-name=>'Nutrition'.$NutritionIndex,-values=>\@Nutrition)),
$query->td($query->textfield(-name=>'NutritionKcal'.$NutritionIndex,-size=>3,-maxlength=>3)),
$query->td($query->popup_menu(-name=>'NutritionSupplement'.$NutritionIndex,-values=>\@Supplement)),
$query->td($query->popup_menu(-name=>'NutritionRoute'.$NutritionIndex,-values=>\@Route)),
$query->td($query->textfield(-name=>'NutritionAmount'.$NutritionIndex,-size=>5,-maxlength=>5),"cc"),
$query->td($query->textfield(-name=>'NutritionFrequency'.$NutritionIndex,-size=>5,-maxlength=>5)));
}
print $query->TR($query->td($query->textfield(-name=>'Nutrition3',-size=>18,-maxlength=>30)),
	$query->td($query->textfield(-name=>'NutritionKcal3',-size=>3,-maxlength=>3)),
	$query->td($query->textfield(-name=>'NutritionSupplement3',-size=>18,-maxlength=>30)),
	$query->td($query->textfield(-name=>'NutritionRoute3',-size=>4,-maxlength=>4)),
	$query->td($query->textfield(-name=>'NutritionAmount3',-size=>5,-maxlength=>5),"cc"),
	$query->td($query->textfield(-name=>'NutritionFrequency3',-size=>5,-maxlength=>5)));


print "</TABLE></TD></TR><!-- END NUTRITION -->";
print "<TR><TD><HR><B>Discharge Planning</B><TABLE><!-- BEGIN DISCHARGE CHECKS -->";
print $query->TR($query->td($query->checkbox(-name=>'Discharged on Monitor')),
			$query->td($query->checkbox(-name=>'Social Services Involved')));

print "</TABLE></TD></TR><!-- END DISCHARGE CHECKS-->";
print "<TR><TD><HR><B>Studies for Discharge</B><TABLE><!-- BEGIN STUDIES -->";
print "<TR><TD>Study Type</TD><TD>Study Date</TD><TD>Outcome</TD><TD>Comment</TD></TR>";

print $query->TR($query->td($query->popup_menu(-name=>'Apnea',-values=>\@ApneaStudies)),
	$query->td(&Date2k('Apnea')),
	$query->td($query->popup_menu(-name=>'ApneaOutcome',-values=>\@DischargeStudyOutcomes)),
	$query->td($query->textfield(-name=>'ApneaComment',-size=>25,-maxlength=>256)));	

foreach $study (@Studies)
{
print $query->TR($query->td($study),
	$query->td(&Date2k($study)),
	$query->td($query->popup_menu(-name=>$study.'Outcome',-values=>\@DischargeStudyOutcomes)),
	$query->td($query->textfield(-name=>$study.'Comment',-size=>25,-maxlength=>256)));
}

print<<"PRINTLABEL";
</TABLE></TD></TR><!-- END STUDIES -->
<TR><TD><HR><B>Immunizations</B><TABLE ALIGN=LEFT ><!-- BEGIN IMMUNIZATIONS -->
<TR><TD>Type</TD><TD>Date</TD><TD>Comment</TD></TR>
PRINTLABEL

foreach $vaccination (@Vaccinations)
{

print $query->TR($query->td($query->checkbox(-name=>$vaccination)),"\n",
	$query->td(&Date2k($vaccination)),"\n",
	$query->td($query->textfield(-name=>$vaccination.'Comment',-size=>40,-maxlength=>256))),"\n";
}

print<<"PRINTLABEL";
</TABLE></TD></TR><!-- END IMMUNIZATIONS -->
<TR><TD><HR><B>Referral Sources Contacted</B><TABLE align=left><!-- BEGIN REFERRAL SOURCES -->
<TR><TD>Source:</TD><TD>Date:</TD><TD>Comment:</TD></TR>
PRINTLABEL

foreach $referral (@Referral)
{
print "<TR><TD><INPUT type=checkbox name=\"".$referral."\" value=true>".$referral."</TD><TD>";
print &Date2000($referral);
print "</TD><TD><INPUT type=text size=40 maxlength=256 name=\"".$referral."\"></TD></TR>";
}

print "</TABLE></TD></TR><!-- END REFERRAL SOURCES -->\n",
   "<TR><TD><HR><B>Follow-Up Appointments</B><TABLE width=100%><!-- F/U -->\n",
   "<TR><TD>Specialty</TD><TD>Name</TD><TD>Phone Number</TD><TD>Date</TD><TD>Time</TD></TR>\n",
   $query->TR($query->td('PMD'),
	$query->td($query->textfield(-name=>'PMDName',-size=>30,-maxlength=>80)),
	$query->td($query->textfield(-name=>'PMDPhone',-size=>14,-maxlength=>14)),
	$query->td(Date2k('PMD')),
	$query->td(TimeMilitary('PMD')));


foreach $counter (1..4)
{

print $query->TR(
  $query->td($query->textfield(-name=>'Specialty'.$counter,-size=>20,-maxlength=>80)),"\n",
  $query->td($query->textfield(-name=>'SpecialtyName'.$counter,-size=>30,-maxlength=>80)),"\n",
  $query->td($query->textfield(-name=>'SpecialtyPhone'.$counter,-size=>14,-maxlength=>14)),"\n",
  $query->td(&Date2k('Specialty'.$counter)),"\n",
  $query->td(&TimeMilitary('Specialty'.$counter))),"\n";
}

print<<"PRINTLABEL";
</TABLE></TD></TR><!-- F/U -->
<TR><TD><HR><B>Other Comments</B><!-- BEGIN OTHER COMMENTS -->
<textarea rows=5 cols=80 name=OtherComments></textarea><!-- END OTHER COMMENTS -->
</TD></TR><TR><TD><HR><B>Copies to:</B><TABLE><!-- BEGIN COPIES TO WHOM -->
<TR><TD>Name</TD><TD>Address</TD></TR>
PRINTLABEL

#Address List for Copies
foreach $counter (1..4)
{
print $query->TR(
	$query->td($query->textfield(-name=>'Copy'.$counter,-size=>30,-maxlength=>40)),"\n",
	$query->td($query->textfield(-name=>'Address'.$counter,-size=>60,-maxlength=>256))),"\n";
}

print<<"PRINTLABEL";
</TABLE></TD></TR><!-- END COPIES TO WHOM -->
<TR><TD><HR><B>Copies to:</B><TABLE><!-- BEGIN SIGNATURE -->
PRINTLABEL

print $query->TR(
	$query->td('Discharge Summary Completed By:'),
	$query->td($query->textfield(-name=>'DCSummaryAuthor', -size=>30, -maxlength=>60))),
	$query->TR(
	$query->td('Discharge Summary Completed On:'),
	$query->td(&Date2k('DCSummary')));

print<<"PRINTLABEL";
</TABLE><!-- END SIGNATURE -->
<TR><TD><HR><TABLE width=100%><!-- BEGIN BUTTONS -->
<TR><TD align=left>To accept these data, press <Input TYPE=Submit></TD>
<TD align=right>To Start again, press <Input TYPE=Reset></TD>
</TR></TABLE><!-- END BUTTONS -->
</TD></TR></TABLE><!-- END MAIN -->

PRINTLABEL
print $query->endform;
print $query->end_html;

