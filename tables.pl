#tables.pl: subroutines related to tables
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

#####
# Nibble works just like chop and can be used on both strings and lists.
# It eats and spits out the first character, shortening the submitted
# string by one character.  For a list, it will nibble off the first
# character of each element.
#####

sub nibble
{
my ($temp)=substr($_[0],0,1);
foreach $i (0..$#_)
   {
   $_[$i]=substr($_[$i],1,length($_[$i])-1);
   }
return $temp;
}

#######
#Pseudotable generates tabular output.  It accepts a list which should be
#in the format of: 
#      &Pseudotable(justification,length of field,text);
#      where justification is the string "left" or "right" (no center!)
#         
#The intention of this subroutine is to generate tabular output for
#fixed pitch character display.
#######

sub Pseudotable
{
local (@copy) = @_;
local ($element) = 0;
local ($more)=1;
local ($position);

while (@copy)
{
$element++;

($justification[$element],$field_len[$element],$field_content[$element])=
   (shift(@copy),shift(@copy),shift(@copy));
if ($justification[$element] eq "left") 
   {$justification[$element] = "-";}
else
   {$justification[$element] = "";}
   $field_content[$element]=~ s/\n/ /g;
   $field_content[$element]=~ s/[ ][ ]*/ /g;
}

while($more)
{
$more=0;
   foreach $index (1..$element)
   {
   while(substr($field_content[$index],0,1) eq " ")
      {
      &nibble($field_content[$index]);
      }
   $extract=substr($field_content[$index],0,$field_len[$index]);
   $field_content[$index]=substr($field_content[$index],$field_len[$index],
        length($field_content[$index])-$field_len[$index]);
   $position=rindex($extract," ");
   if ($position > -1 && length($extract) == $field_len[$index])
   {
   $field_content[$index]=substr($extract,$position+1,
              length($extract)-$position-1).
              $field_content[$index];
   $extract=substr($extract,0,$position);
   }    
   if($field_content[$index]){$more=1}
   print sprintf("%".$justification[$index].$field_len[$index]."s",
        $extract);
   }
   print "\n";
}

return ();
}

1;

